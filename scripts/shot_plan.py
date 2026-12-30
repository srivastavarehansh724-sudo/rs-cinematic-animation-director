#!/usr/bin/env python3
"""Estimate shots/clips and optionally write a CSV shot-list skeleton."""
import argparse
import csv
import math
import sys
from pathlib import Path

COLUMNS = ['shot_id', 'chapter', 'start_sec', 'end_sec', 'duration_sec', 'characters', 'hair_state', 'wardrobe_state', 'set', 'style_id', 'shot_size', 'lens_feel', 'camera_move', 'blocking', 'action', 'dialogue', 'emotion', 'light_sources', 'physics_systems', 'physics_evidence', 'exploded_parts', 'assembly_state', 'function_flow', 'accuracy_level', 'label_mode', 'ghost_reveal_level', 'ghost_evidence', 'caption_mode', 'caption_color_map', 'props', 'continuity_in', 'continuity_out', 'prompt_id', 'model_route', 'qc_status', 'defect_fix_status']

def main() -> int:
    p = argparse.ArgumentParser(description="Estimate animation shots/clips from duration.")
    p.add_argument("--duration", type=float, required=True, help="Target final duration in seconds")
    p.add_argument("--clip-seconds", type=float, default=5.0, help="Seconds generated per model clip")
    p.add_argument("--avg-shot-seconds", type=float, default=4.0, help="Average edited shot length")
    p.add_argument("--retake-percent", type=float, default=30.0, help="Retake allowance percent")
    p.add_argument("--csv", type=Path, help="Optional CSV skeleton output path")
    args = p.parse_args()
    if args.duration <= 0 or args.clip_seconds <= 0 or args.avg_shot_seconds <= 0:
        p.error("duration, clip-seconds and avg-shot-seconds must be positive")
    shots = math.ceil(args.duration / args.avg_shot_seconds)
    clips = math.ceil(args.duration / args.clip_seconds)
    clips_with_retakes = math.ceil(clips * (1 + args.retake_percent / 100))
    raw_seconds = clips_with_retakes * args.clip_seconds
    print(f"Target duration: {args.duration:g}s")
    print(f"Estimated edited shots: {shots} at {args.avg_shot_seconds:g}s average")
    print(f"Generated clips before retakes: {clips} at {args.clip_seconds:g}s each")
    print(f"Clips with {args.retake_percent:g}% retake allowance: {clips_with_retakes}")
    print(f"Raw generated seconds with retakes: {raw_seconds:g}s")
    print("Budget gate: pilot hero dialogue + action/physics shots before batch generation.")
    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with args.csv.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=COLUMNS)
            writer.writeheader()
            t = 0.0
            for i in range(1, shots + 1):
                dur = min(args.avg_shot_seconds, args.duration - t)
                row = {c: "" for c in COLUMNS}
                row.update({"shot_id": f"S{i:03d}", "chapter": "1", "start_sec": f"{t:g}", "end_sec": f"{t+dur:g}", "duration_sec": f"{dur:g}", "prompt_id": f"P{i:03d}", "model_route": "verify-current-model", "caption_mode": "off", "qc_status": "pending", "defect_fix_status": "open"})
                writer.writerow(row)
                t += dur
        print(f"CSV skeleton written: {args.csv}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
