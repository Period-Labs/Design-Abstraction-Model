from pathlib import Path

import pytest

PIL = pytest.importorskip("PIL")
from PIL import Image

from dam_experiment.visual import build_image_analysis_request, critique_visual_plan
from dam_experiment.visual_analyzer import analyze_image


def _save(path: Path, image: Image.Image) -> Path:
    image.save(path)
    return path


def test_dark_quiet_region_recommends_white_text(tmp_path):
    path = _save(tmp_path / "dark.png", Image.new("RGB", (400, 300), (25, 25, 25)))
    evidence = analyze_image(
        path,
        overlay_regions=[{"id": "headline", "x": 0.1, "y": 0.1, "width": 0.6, "height": 0.2}],
        target_aspect_ratio=4 / 3,
    )
    region = evidence["overlay_regions"][0]
    assert region["recommended_text_tone"] == "white"
    assert region["white_text_contrast"] > 4.5
    assert region["negative_space_score"] > 0.8
    assert evidence["crop"]["retained_fraction"] == 1.0


def test_checkerboard_has_lower_negative_space_than_flat_image(tmp_path):
    flat = Image.new("RGB", (256, 256), (128, 128, 128))
    checker = Image.new("RGB", (256, 256), "white")
    px = checker.load()
    for y in range(256):
        for x in range(256):
            if ((x // 8) + (y // 8)) % 2:
                px[x, y] = (0, 0, 0)

    flat_path = _save(tmp_path / "flat.png", flat)
    checker_path = _save(tmp_path / "checker.png", checker)
    region = [{"id": "headline", "x": 0, "y": 0, "width": 1, "height": 1}]
    flat_ev = analyze_image(flat_path, overlay_regions=region)
    checker_ev = analyze_image(checker_path, overlay_regions=region)
    assert flat_ev["overlay_regions"][0]["negative_space_score"] > checker_ev["overlay_regions"][0]["negative_space_score"]


def test_extreme_aspect_ratio_reports_crop_pressure(tmp_path):
    path = _save(tmp_path / "wide.png", Image.new("RGB", (1200, 300), (80, 90, 100)))
    evidence = analyze_image(path, target_aspect_ratio=1.0)
    assert evidence["crop"]["retained_fraction"] == 0.25
    assert evidence["crop"]["crop_required_fraction"] == 0.75


def test_overlay_geometry_becomes_normalized_analysis_region():
    model = {
        "objects": [
            {"id": "hero", "type": "image", "semantic_role": "primary-visual", "geometry": {"x": 0, "y": 0, "width": 800, "height": 800}},
            {"id": "headline", "type": "text", "geometry": {"x": 80, "y": 80, "width": 400, "height": 160}, "render_style": {"overlay": True}},
        ]
    }
    request = build_image_analysis_request(model)
    assert request["target_aspect_ratio"] == 1.0
    assert request["overlay_regions"] == [{"id": "headline", "x": 0.1, "y": 0.1, "width": 0.5, "height": 0.2}]


def test_visual_critic_consumes_measured_crop_and_overlay_evidence(tmp_path):
    path = _save(tmp_path / "dark.png", Image.new("RGB", (800, 800), (20, 20, 20)))
    evidence = analyze_image(
        path,
        overlay_regions=[{"id": "headline", "x": 0.1, "y": 0.1, "width": 0.5, "height": 0.2}],
        target_aspect_ratio=1.0,
    )
    plan = {
        "asset_brief": {"status": "provided", "slot": "primary-visual"},
        "binding": {"status": "bound-user-asset", "asset": str(path)},
        "pattern_requirements": {"evaluation_needed": ["overlay-legibility", "crop-suitability", "subject-occlusion"]},
    }
    critique = critique_visual_plan(plan, evidence)
    assert not any(u["type"] == "overlay-legibility" for u in critique["unknowns"])
    assert any(o["type"] == "overlay-legibility" for o in critique["observations"])
    assert any(u["type"] == "subject-occlusion" for u in critique["unknowns"])
