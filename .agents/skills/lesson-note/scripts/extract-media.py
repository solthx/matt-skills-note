#!/usr/bin/env python3
"""Extract low-bitrate mono audio and deduplicated scene-change keyframes with original timestamps.

Designed for quota-efficient, high-accuracy coding tutorial analysis:
- Audio: 64 kbps mono MP3 (~0.5 MB/min), preserving 100% of spoken explanations.
- Frames: 1280px-wide JPEG keyframes captured on scene changes (with periodic fallback),
  named with exact original video timestamps (frame_NN_MMmSSs.jpg) so code, terminal output,
  and diffs remain crisp without paying multimodal tokens for static repeated frames.
"""

import argparse
import os
import re
import subprocess
import sys


def probe_duration(video_path: str) -> float:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            video_path,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(res.stdout.strip())


def extract(
    video_path: str,
    out_dir: str,
    start_sec: float = 0.0,
    end_sec: float | None = None,
    scene_thresh: float = 0.08,
    min_gap: float = 4.0,
    max_gap: float = 25.0,
    width: int = 1280,
) -> None:
    os.makedirs(out_dir, exist_ok=True)
    frames_dir = os.path.join(out_dir, "frames")
    os.makedirs(frames_dir, exist_ok=True)

    # Clean stale frames in out_dir/frames if re-running
    for existing in os.listdir(frames_dir):
        if existing.endswith(".jpg"):
            os.remove(os.path.join(frames_dir, existing))

    total_dur = probe_duration(video_path)
    duration_arg = (end_sec - start_sec) if end_sec is not None else None

    # 1. Extract 64kbps mono mp3 audio
    audio_path = os.path.join(out_dir, "audio.mp3")
    audio_cmd = ["ffmpeg", "-y", "-v", "error"]
    if start_sec > 0:
        audio_cmd += ["-ss", str(start_sec)]
    audio_cmd += ["-i", video_path]
    if duration_arg is not None:
        audio_cmd += ["-t", str(duration_arg)]
    audio_cmd += ["-vn", "-ac", "1", "-ar", "24000", "-b:a", "64k", audio_path]
    subprocess.run(audio_cmd, check=True)

    # 2. Extract deduplicated scene-change + periodic fallback keyframes
    tmp_pattern = os.path.join(frames_dir, "raw_%03d.jpg")
    vf = (
        f"fps=1,select='eq(n,0)+gt(scene,{scene_thresh})*gte(t-prev_selected_t,{min_gap})"
        f"+gte(t-prev_selected_t,{max_gap})',scale={width}:-2,showinfo"
    )
    frame_cmd = ["ffmpeg", "-y", "-v", "info"]
    if start_sec > 0:
        frame_cmd += ["-ss", str(start_sec)]
    frame_cmd += ["-i", video_path]
    if duration_arg is not None:
        frame_cmd += ["-t", str(duration_arg)]
    frame_cmd += ["-vf", vf, "-vsync", "vfr", "-q:v", "4", tmp_pattern]
    res = subprocess.run(frame_cmd, capture_output=True, text=True, check=True)

    pts_list = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", res.stderr)]
    raw_files = sorted(
        f for f in os.listdir(frames_dir) if f.startswith("raw_") and f.endswith(".jpg")
    )

    renamed = []
    for idx, fname in enumerate(raw_files):
        rel_t = pts_list[idx] if idx < len(pts_list) else 0.0
        abs_t = start_sec + rel_t
        mm, ss = divmod(int(round(abs_t)), 60)
        new_name = f"frame_{idx + 1:02d}_{mm:02d}m{ss:02d}s.jpg"
        os.rename(os.path.join(frames_dir, fname), os.path.join(frames_dir, new_name))
        renamed.append(new_name)

    tot_mm, tot_ss = divmod(int(round(total_dur)), 60)
    audio_mb = os.path.getsize(audio_path) / (1024 * 1024)
    frames_mb = sum(
        os.path.getsize(os.path.join(frames_dir, f)) for f in renamed
    ) / (1024 * 1024)

    print(f"Video: {os.path.basename(video_path)} (duration {tot_mm:02d}:{tot_ss:02d})")
    print(f"Output: {out_dir}")
    print(f"Audio: audio.mp3 ({audio_mb:.2f} MB)")
    print(f"Frames: {len(renamed)} JPEGs ({frames_mb:.2f} MB total)")
    for f in renamed:
        print(f"  {f}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract mono audio + deduplicated timestamped keyframes from a lesson video."
    )
    parser.add_argument("video", help="Path to input .mp4 video file")
    parser.add_argument("out_dir", help="Output directory for audio.mp3 and frames/")
    parser.add_argument("--start", type=float, default=0.0, help="Start offset in seconds")
    parser.add_argument("--end", type=float, default=None, help="End offset in seconds")
    parser.add_argument(
        "--scene-thresh",
        type=float,
        default=0.08,
        help="ffmpeg scene-change threshold (default: 0.08)",
    )
    parser.add_argument(
        "--min-gap",
        type=float,
        default=4.0,
        help="Minimum seconds between consecutive scene-change frames (default: 4.0)",
    )
    parser.add_argument(
        "--max-gap",
        type=float,
        default=25.0,
        help="Maximum seconds before forcing a fallback frame (default: 25.0)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1280,
        help="Keyframe output width in pixels (default: 1280)",
    )
    args = parser.parse_args()

    extract(
        video_path=args.video,
        out_dir=args.out_dir,
        start_sec=args.start,
        end_sec=args.end,
        scene_thresh=args.scene_thresh,
        min_gap=args.min_gap,
        max_gap=args.max_gap,
        width=args.width,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
