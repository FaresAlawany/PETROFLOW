"""Assemble all rendered 1080p60 Manim Slide beats into one continuous presentation video (.mp4).

Adds clean readable pause holds after each beat completes (so charts, KPIs, and
formulas can be read comfortably), blends smooth warm-ivory paper (#F8F6F0) transitions
between scenes, and encodes with high-quality H.264 + faststart metadata.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import av
from manim_slides.config import PresentationConfig

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SLIDES_DIR = PROJECT_ROOT / "slides"
DEFAULT_OUTPUT = PROJECT_ROOT / "presentation" / "US_Petroleum_Supply_Chain_Presentation.mp4"

SCENE_ORDER = [
    "Scene01_IntroParadox",
    "Scene02_GalaxyAndAudit",
    "Scene03_ConcentrationHHI",
    "Scene04_DomesticCirculatory",
    "Scene05_RefiningBottleneck",
    "Scene06_PricesAndCrackSpread",
    "Scene07_SupplyShockSimulator",
    "Scene08_Synthesis",
]

PAPER_HEX = "#F8F6F0"


def _probe_video(path: Path) -> tuple[float, int]:
    """Return ``(duration_seconds, frame_count)`` using exact frame metadata."""
    with av.open(str(path)) as container:
        vs = container.streams.video[0]
        fps = float(vs.average_rate or 60)
        frames = int(vs.frames or 0)
        if frames > 0:
            return frames / fps, frames
        dur = float(vs.duration * vs.time_base)
        return dur, int(round(dur * fps))


def build_single_video(
    output_path: Path = DEFAULT_OUTPUT,
    slides_dir: Path = SLIDES_DIR,
    scenes: list[str] = SCENE_ORDER,
    beat_hold_sec: float = 2.2,
    title_hold_sec: float = 3.0,
    closing_hold_sec: float = 4.0,
    scene_fade_sec: float = 0.35,
    crf: int = 17,
) -> tuple[int, float]:
    """Concatenate all rendered beats into one continuous 1080p60 MP4 video.

    Returns ``(beat_count, output_duration_seconds)``.
    """
    clips: list[tuple[Path, float, bool]] = []
    for scene_idx, scene in enumerate(scenes):
        cfg_path = (slides_dir / f"{scene}.json").resolve()
        if not cfg_path.is_file():
            raise FileNotFoundError(f"Missing rendered scene config: {cfg_path}")
        cfg = PresentationConfig.from_file(cfg_path)
        n_beats = len(cfg.slides)
        for beat_idx, sc in enumerate(cfg.slides):
            is_title = scene_idx == 0 and beat_idx == 0
            is_closing = scene_idx == len(scenes) - 1 and beat_idx == n_beats - 1
            is_scene_end = (beat_idx == n_beats - 1) and not is_closing

            if is_title:
                hold = title_hold_sec
            elif is_closing:
                hold = closing_hold_sec
            elif is_scene_end:
                hold = beat_hold_sec + scene_fade_sec
            else:
                hold = beat_hold_sec

            clips.append((sc.file.resolve(), hold, is_scene_end))

    cmd = ["ffmpeg", "-y"]
    filter_parts: list[str] = []
    concat_inputs: list[str] = []

    for idx, (clip_path, hold_sec, is_scene_end) in enumerate(clips):
        cmd.extend(["-i", str(clip_path)])
        dur_sec, _ = _probe_video(clip_path)
        total_seg_dur = dur_sec + hold_sec
        chain = [
            f"[{idx}:v]fps=60",
            "setpts=PTS-STARTPTS",
            f"tpad=stop_mode=clone:stop_duration={hold_sec:.3f}",
        ]
        if is_scene_end and scene_fade_sec > 0:
            fade_start = max(0.0, total_seg_dur - scene_fade_sec)
            chain.append(f"fade=t=out:st={fade_start:.3f}:d={scene_fade_sec:.3f}:color={PAPER_HEX}")

        label = f"v{idx}"
        filter_parts.append(",".join(chain) + f"[{label}]")
        concat_inputs.append(f"[{label}]")

    filter_parts.append(f"{''.join(concat_inputs)}concat=n={len(clips)}:v=1:a=0[vout]")
    filter_complex = ";".join(filter_parts)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    cmd.extend(
        [
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            str(crf),
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(output_path),
        ]
    )

    subprocess.run(cmd, check=True)
    out_dur, _ = _probe_video(output_path)
    return len(clips), out_dur


if __name__ == "__main__":
    n_clips, duration = build_single_video()
    size_mb = DEFAULT_OUTPUT.stat().st_size / (1024 * 1024)
    print(f"Built {DEFAULT_OUTPUT} ({n_clips} beats, {duration:.2f}s / {duration/60:.2f}m, {size_mb:.2f} MB)")
