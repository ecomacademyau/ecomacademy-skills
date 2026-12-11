#!/usr/bin/env python3
"""Edit pass for AI UGC scene clips: tighten pauses, even the audio, burn captions, check.

Runs inside Higgsfield's cloud sandbox (sandbox_exec), which has ffmpeg and faster-whisper.

    python3 edit_pass.py plan.json

plan.json:
{
  "out": "out/H1_final.mp4",            # captioned final
  "clean": "out/H1_clean.mp4",          # same edit, no captions (keep it)
  "lang": "en",
  "pieces": [                            # in story order
    {"file": "H1.mp4"},
    {"file": "S3.mp4", "protect": true}, # keep this clip's inner pauses (a sip, a reaction)
    {"file": "S2.mp4", "keep_head": true}# keep the action before the first word
  ],
  "script": "every spoken line, in order, as the script writes it",
  "captions": true,                      # default true
  "caption_y": 0.62,                     # caption centre, fraction of height from the top
  "caption_ranges": [{"start": 0, "end": 3.5, "cy": 0.25}]   # optional per-range placement
}

What it does, per the skill's edit rules:
- trims each clip to 0.10 s before its first word and 0.08 s after its last (unless keep_head/keep_tail);
- cuts every pause between words longer than 0.25 s down to about 0.18 s (unless protect);
- gives each take one gain so its speech sits at the same level, short fades at every join;
- joins with hard cuts, levels the whole edit to -16 LUFS with peaks under -1 dBTP;
- burns short TikTok-style captions (at most 5 words, white with a black outline) from the
  final's own word timings, spelled as the script spells them where the words match;
- re-transcribes the final and writes a report: duration, loudness, true peak, any pause left
  over 0.25 s, and the final transcript for checking against the script.
"""
import json, os, re, subprocess, sys

FFMPEG = "ffmpeg"
GAP_MAX, GAP_KEEP, HEAD, TAIL = 0.25, 0.18, 0.10, 0.08
TARGET_LUFS, TARGET_TP = -16.0, -1.5


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("command failed: " + " ".join(cmd[:6]) + "\n" + r.stderr[-1500:])
    return r


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(r.stdout.strip())


_model = None
def words(path, lang):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("small", compute_type="int8")
    segs, _ = _model.transcribe(path, language=lang, word_timestamps=True, vad_filter=False)
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words if w.word.strip()]


def silences(path, a, b):
    """Real silences between a and b, found in the audio itself. The threshold adapts to the
    clip: AI clips carry room tone around -35 to -30 dB, so a fixed -40 dB finds nothing."""
    r = subprocess.run([FFMPEG, "-hide_banner", "-ss", str(a), "-to", str(b), "-i", path, "-af",
                        "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"mean_volume:\s+(-?[\d.]+) dB", r.stderr)
    thr = max(-45.0, min(-28.0, (float(m[-1]) if m else -30.0) - 10.0))
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", path, "-af",
                        f"silencedetect=noise={thr}dB:d={GAP_MAX}", "-f", "null", "-"],
                       capture_output=True, text=True)
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(st, en)), thr


def keep_spans(path, ws, dur, protect, keep_head, keep_tail):
    """Spans of the clip to keep, in seconds. Heads and tails come from the word timings checked
    against the audio (never clipping a word); inner pauses are cut only where the audio is
    really silent, down to about 0.18 s."""
    if not ws:
        return [(0.0, dur)], None
    first, last = ws[0][0], ws[-1][1]
    sil, thr = silences(path, max(0.0, first), min(dur, last))
    lead = [e for s0, e in sil if s0 <= 0.05 and e <= first + 0.3]
    trail = [s0 for s0, e in sil if s0 >= last - 0.3 and e >= dur - 0.1]
    start = 0.0 if keep_head else max(0.0, min(first, lead[0] if lead else first) - HEAD)
    end = dur if keep_tail else min(dur, max(last, trail[0] if trail else last) + TAIL)
    if protect:
        return [(round(start, 3), round(end, 3))], thr
    spans, cur = [], start
    for s0, e in sil:
        if s0 > start + 0.05 and e < end - 0.05 and e - s0 > GAP_MAX:
            spans.append((cur, s0 + TAIL))
            cur = e - HEAD
    spans.append((cur, end))
    return [(round(a, 3), round(b, 3)) for a, b in spans if b - a > 0.05], thr


def speech_gain(path, ws):
    """dB to add so this take's speech sits at -16 LUFS (measured over its speech span)."""
    if not ws:
        return 0.0
    a, b = ws[0][0], ws[-1][1]
    r = subprocess.run([FFMPEG, "-hide_banner", "-ss", str(a), "-to", str(b), "-i", path, "-af",
                        "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    if not m or float(m[-1]) < -70:
        return 0.0
    return max(-12.0, min(12.0, TARGET_LUFS - float(m[-1])))


def cut_piece(src, spans, gain, out):
    """Render the kept spans of one clip as one piece (hard cuts, 15 ms fades at each cut)."""
    parts, n = [], len(spans)
    for i, (a, b) in enumerate(spans):
        d = b - a
        f = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" \
            f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,volume={gain}dB," \
            f"afade=t=in:d=0.015,afade=t=out:st={max(0, d - 0.015):.3f}:d=0.015[a{i}];"
        parts.append(f)
    concat = "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-filter_complex",
         "".join(parts) + concat, "-map", "[v]", "-map", "[a]", "-r", "24", "-c:v", "libx264",
         "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000",
         "-ac", "2", out])


def join_and_level(pieces, out):
    """Join with the concat filter (re-encoded, so every join is clean), then level to -16 LUFS."""
    inputs, chain = [], ""
    for i, p in enumerate(pieces):
        inputs += ["-i", p]
        chain += f"[{i}:v][{i}:a]"
    chain += f"concat=n={len(pieces)}:v=1:a=1[v][a0];[a0]loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11,aresample=48000[a]"
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", chain,
         "-map", "[v]", "-map", "[a]", "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", out])


def cues(ws, script):
    """Group final word timings into short caption cues, spelled like the script. Whisper splits
    or mishears some words ("39 .95", "getdose .co", a brand name), so up to three transcript
    words can match one script word, and a close spelling takes the script's."""
    import difflib
    sw = script.split()
    norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    toks, i, j = [], 0, 0
    while i < len(ws):
        best = None
        for k in range(j, min(j + 4, len(sw))):
            target = norm(sw[k])
            if not target:
                continue
            for n in (1, 2, 3):
                if i + n > len(ws):
                    break
                got = norm("".join(w for _, _, w in ws[i:i + n]))
                ratio = 1.0 if got == target else difflib.SequenceMatcher(None, got, target).ratio()
                need = 0.85 if n > 1 else (0.65 if len(target) >= 4 else 1.0)
                if n > 1 and abs(len(got) - len(target)) > 1:
                    continue
                if ratio >= need and (best is None or ratio > best[0]):
                    best = (ratio, k, n)
            if best and best[0] == 1.0:
                break
        if best:
            _, k, n = best
            toks.append((ws[i][0], ws[i + n - 1][1], sw[k])); i += n; j = k + 1
        else:
            toks.append(ws[i]); i += 1
    out, cur = [], []
    for (a, b, txt) in toks:
        if cur and (len(cur) >= 5 or a - cur[-1][1] > 0.35):
            out.append(cur); cur = []
        cur.append((a, b, txt))
        if re.search(r"[.?!,]$", txt) and len(cur) >= 2:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    res = []
    for n_, c in enumerate(out):
        end = c[-1][1] + 0.15
        if n_ + 1 < len(out):
            end = min(end, out[n_ + 1][0][0])
        res.append((c[0][0], end, " ".join(t for _, _, t in c)))
    return res


def ass_time(t):
    h, rem = divmod(max(0.0, t), 3600); m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def burn(clean, cue_list, y_default, ranges, out):
    w, h = map(int, run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "stream=width,height", "-of", "csv=p=0", clean]).stdout.strip().split(","))
    size = max(18, round(h * 0.042))
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: %d\nPlayResY: %d\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, "
            "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\n"
            "Style: Cap,Montserrat SemiBold,%d,&H00FFFFFF,&H00000000,&H00000000,0,1,%.1f,0,5,40,40,0\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Text\n") % (w, h, size, max(1.5, size * 0.09))
    lines = []
    for a, b, text in cue_list:
        cy = y_default
        for r in ranges or []:
            if r["start"] <= a < r["end"]:
                cy = r.get("cy", cy)
        lines.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,{{\\pos({w // 2},{int(h * cy)})}}{text}")
    ass = out + ".ass"
    open(ass, "w").write(head + "\n".join(lines) + "\n")
    run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", "-i", clean, "-vf", f"subtitles={ass}",
         "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
         "-movflags", "+faststart", out])


def loudness(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", path, "-vn", "-af", "loudnorm=print_format=summary",
                        "-f", "null", "-"], capture_output=True, text=True)
    i = re.search(r"Input Integrated:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.search(r"Input True Peak:\s+(-?[\d.]+) dBTP", r.stderr)
    return (float(i.group(1)) if i else None, float(p.group(1)) if p else None)


def main():
    plan = json.load(open(sys.argv[1]))
    lang = plan.get("lang", "en")
    os.makedirs(os.path.dirname(plan["clean"]) or ".", exist_ok=True)
    work = os.path.join(os.path.dirname(plan["clean"]) or ".", "pieces")
    os.makedirs(work, exist_ok=True)
    report = {"pieces": []}
    rendered = []
    for i, p in enumerate(plan["pieces"]):
        src = p["file"]; dur = duration(src); ws = words(src, lang)
        spans, thr = keep_spans(src, ws, dur, p.get("protect"), p.get("keep_head"), p.get("keep_tail"))
        gain = speech_gain(src, ws)
        out = os.path.join(work, f"{i:02d}.mp4")
        cut_piece(src, spans, round(gain, 2), out)
        rendered.append(out)
        report["pieces"].append({"file": src, "seconds_in": round(dur, 2),
                                 "seconds_out": round(sum(b - a for a, b in spans), 2),
                                 "spans": spans, "silence_db": thr, "gain_db": round(gain, 2)})
    join_and_level(rendered, plan["clean"])
    fw = words(plan["clean"], lang)
    final = plan["clean"]
    if plan.get("captions", True):
        burn(plan["clean"], cues(fw, plan.get("script", "")), plan.get("caption_y", 0.62),
             plan.get("caption_ranges"), plan["out"])
        final = plan["out"]
    sil, _ = silences(plan["clean"], fw[0][0], fw[-1][1]) if fw else ([], None)
    gaps = [(round(a, 2), round(b - a, 2)) for a, b in sil if a > fw[0][0] and b < fw[-1][1] and b - a > GAP_MAX + 0.02]
    lufs, peak = loudness(final)
    report.update({"final": final, "clean": plan["clean"], "seconds": round(duration(final), 2),
                   "lufs": lufs, "true_peak_dbtp": peak, "pauses_over_0.25s": gaps,
                   "transcript": " ".join(w for _, _, w in fw)})
    json.dump(report, open(os.path.splitext(final)[0] + ".report.json", "w"), indent=1)
    print(json.dumps({k: report[k] for k in ("final", "seconds", "lufs", "true_peak_dbtp", "pauses_over_0.25s")}))
    print("TRANSCRIPT:", report["transcript"])


if __name__ == "__main__":
    main()
