from dam_experiment.semantic_visual import evaluate_semantic_overlay, semantic_safe_grid


def evidence():
    return {
        "semantic_evidence_version": "0.1-experimental",
        "provider": {"name": "fixture-detector", "version": "test"},
        "regions": [
            {
                "id": "face-1",
                "label": "face",
                "box": {"x": 0.55, "y": 0.12, "width": 0.25, "height": 0.28},
                "importance": 1.0,
                "confidence": 0.95,
            },
            {
                "id": "product-1",
                "label": "product",
                "box": {"x": 0.48, "y": 0.52, "width": 0.32, "height": 0.35},
                "importance": 0.9,
                "confidence": 0.9,
            },
        ],
    }


def test_overlay_intersection_reports_subject_occlusion_risk():
    overlays = [{"id": "headline", "x": 0.50, "y": 0.10, "width": 0.42, "height": 0.20}]
    result = evaluate_semantic_overlay(evidence(), overlays)
    assert result["risks"]
    assert result["risks"][0]["type"] == "subject-occlusion"
    assert result["risks"][0]["semantic_region"] == "face-1"


def test_non_overlapping_overlay_does_not_report_occlusion():
    overlays = [{"id": "headline", "x": 0.02, "y": 0.02, "width": 0.25, "height": 0.12}]
    result = evaluate_semantic_overlay(evidence(), overlays)
    assert result["risks"] == []


def test_semantic_safe_grid_prefers_unoccupied_regions():
    result = semantic_safe_grid(evidence(), columns=4, rows=4)
    assert len(result["best_cells"]) == 4
    assert result["best_cells"][0]["semantic_safe_score"] >= result["best_cells"][-1]["semantic_safe_score"]
    occupied = next(c for c in result["cells"] if c["column"] == 2 and c["row"] == 0)
    empty = next(c for c in result["cells"] if c["column"] == 0 and c["row"] == 0)
    assert empty["semantic_safe_score"] > occupied["semantic_safe_score"]
