#!/usr/bin/env python3
"""Report media facts with ffprobe and loudness with ffmpeg when available."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

def run(cmd):
    return subprocess.run(cmd, text=True, capture_output=True, check=False)

def main() -> int:
    p = argparse.ArgumentParser(description="QC a final video/audio file with ffprobe/ffmpeg.")
    p.add_argument("file", type=Path, help="Media file to inspect")
    p.add_argument("--skip-loudness", action="store_true", help="Skip ffmpeg loudness scan")
    args = p.parse_args()
    if not args.file.is_file():
        print(f"ERROR: file not found: {args.file}")
        return 2
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        print("ffprobe not found. Install ffmpeg to inspect duration/resolution/fps/audio.")
        return 1
    cmd = [ffprobe, "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,channels,sample_rate", "-of", "json", str(args.file)]
    result = run(cmd)
    if result.returncode != 0:
        print("ffprobe failed:")
        print(result.stderr.strip())
        return 1
    data = json.loads(result.stdout or "{}")
    fmt = data.get("format", {})
    print(f"File: {args.file}")
    print(f"Duration: {float(fmt.get('duration', 0)):.2f}s")
    print(f"Size: {int(fmt.get('size', 0))} bytes")
    print(f"Bit rate: {fmt.get('bit_rate', 'unknown')}")
    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video":
            fps = stream.get("avg_frame_rate") or stream.get("r_frame_rate") or "unknown"
            print(f"Video: {stream.get('codec_name')} {stream.get('width')}x{stream.get('height')} fps={fps}")
        elif stream.get("codec_type") == "audio":
            print(f"Audio: {stream.get('codec_name')} channels={stream.get('channels')} sample_rate={stream.get('sample_rate')}")
    if args.skip_loudness:
        return 0
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("ffmpeg not found; loudness scan skipped.")
        return 0
    loud = run([ffmpeg, "-hide_banner", "-i", str(args.file), "-af", "loudnorm=print_format=json", "-f", "null", "-"])
    match = re.search(r"\{\s*\"input_i\".*?\}", loud.stderr, re.S)
    if match:
        try:
            stats = json.loads(match.group(0))
            print(f"Loudness integrated: {stats.get('input_i')} LUFS")
            print(f"True peak: {stats.get('input_tp')} dBTP")
            print("Target guide: about -14 LUFS, true peak at or below -1 dBTP.")
        except json.JSONDecodeError:
            print("Loudness scan ran but JSON could not be parsed.")
    else:
        print("Loudness scan did not return stats; check that the file has audio.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
