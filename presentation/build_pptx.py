"""Build an executive 1080p60 animated PowerPoint deck (.pptx) from rendered Manim Slides.

Uses the verified Manim Slides JSON metadata in ``slides/``, embeds each 1080p60
MP4 beat with auto-play enabled and a crisp final-frame PNG poster image (so static
views, Slide Sorter, and non-video viewers display every completed chart/table instead
of blank entry frames), matches the light warm-paper slide background (#F8F6F0), and
preserves all speaker notes.
"""

from __future__ import annotations

import mimetypes
import tempfile
from pathlib import Path

import pptx
from manim_slides.config import PresentationConfig, SlideType
from manim_slides.convert import (
    FrameIndex,
    _auto_play_pptx_media,
    read_image_from_video_file,
)
from pptx.dml.color import RGBColor
from pptx.util import Emu

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SLIDES_DIR = PROJECT_ROOT / "slides"
DEFAULT_OUTPUT = PROJECT_ROOT / "presentation" / "US_Petroleum_Supply_Chain_Presentation.pptx"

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

BG_PAPER_RGB = RGBColor(0xF8, 0xF6, 0xF0)


def build_powerpoint(
    output_path: Path = DEFAULT_OUTPUT,
    slides_dir: Path = SLIDES_DIR,
    scenes: list[str] = SCENE_ORDER,
    width: int = 1920,
    height: int = 1080,
) -> tuple[int, int]:
    """Assemble all rendered scene beats into an auto-playing 16:9 PowerPoint deck.

    Returns ``(total_slides, notes_populated_count)``.
    """
    configs: list[PresentationConfig] = []
    for scene in scenes:
        cfg_path = (slides_dir / f"{scene}.json").resolve()
        if not cfg_path.is_file():
            raise FileNotFoundError(f"Missing rendered scene config: {cfg_path}")
        configs.append(PresentationConfig.from_file(cfg_path))

    prs = pptx.Presentation()
    prs.slide_width = Emu(width * 9525)
    prs.slide_height = Emu(height * 9525)
    blank_layout = prs.slide_layouts[6]

    slide_count = 0
    notes_count = 0

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        for cfg in configs:
            for sc in cfg.slides:
                slide_count += 1
                slide = prs.slides.add_slide(blank_layout)

                # Match warm ivory paper background so transitions have zero blink
                bg_fill = slide.background.fill
                bg_fill.solid()
                bg_fill.fore_color.rgb = BG_PAPER_RGB

                clip_path = sc.file
                if sc.type == SlideType.Image:
                    slide.shapes.add_picture(
                        str(clip_path),
                        0,
                        0,
                        prs.slide_width,
                        prs.slide_height,
                    )
                else:
                    mime_type = mimetypes.guess_type(clip_path)[0] or "video/mp4"
                    poster_path = tmp_path / f"poster_{slide_count:03d}.png"
                    # Final frame guarantees every thumbnail / static preview shows complete visuals
                    poster_img = read_image_from_video_file(clip_path, frame_index=FrameIndex.last)
                    poster_img.save(poster_path)

                    movie = slide.shapes.add_movie(
                        str(clip_path),
                        0,
                        0,
                        prs.slide_width,
                        prs.slide_height,
                        poster_frame_image=str(poster_path),
                        mime_type=mime_type,
                    )
                    _auto_play_pptx_media(movie, loop=sc.loop)

                if sc.notes.strip():
                    slide.notes_slide.notes_text_frame.text = sc.notes.strip()
                    notes_count += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    return slide_count, notes_count


if __name__ == "__main__":
    count, notes = build_powerpoint()
    size_mb = DEFAULT_OUTPUT.stat().st_size / (1024 * 1024)
    print(f"Built {DEFAULT_OUTPUT} ({count} slides, {notes} notes, {size_mb:.2f} MB)")
