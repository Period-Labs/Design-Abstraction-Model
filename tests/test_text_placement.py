from dam_experiment.text_placement import recommend_text_placement


def pixel():
    cells = []
    for row in range(2):
        for col in range(2):
            cells.append({
                "column": col,
                "row": row,
                "negative_space_score": 0.9 if (col, row) == (0, 0) else 0.3,
                "white_text_contrast": 8.0 if (col, row) == (0, 0) else 3.0,
                "black_text_contrast": 2.0 if (col, row) == (0, 0) else 5.0,
                "recommended_text_tone": "white" if (col, row) == (0, 0) else "black",
            })
    return {"negative_space": {"grid": {"columns": 2, "rows": 2}, "cells": cells}}


def semantic():
    cells = []
    for row in range(2):
        for col in range(2):
            score = 1.0 if (col, row) == (0, 0) else 0.2
            cells.append({
                "column": col,
                "row": row,
                "box": {"x": col / 2, "y": row / 2, "width": 0.5, "height": 0.5},
                "semantic_safe_score": score,
                "contributors": [],
            })
    return {"safe_regions": {"grid": {"columns": 2, "rows": 2}, "cells": cells}}


def test_combined_evidence_prefers_quiet_semantically_safe_cell():
    result = recommend_text_placement(pixel(), semantic(), top_k=2)
    winner = result["candidates"][0]
    assert (winner["column"], winner["row"]) == (0, 0)
    assert winner["recommended_text_tone"] == "white"


def test_missing_semantic_evidence_does_not_crash():
    result = recommend_text_placement(pixel(), None, top_k=1)
    assert result["candidates"]


def test_missing_pixel_evidence_does_not_crash():
    result = recommend_text_placement(None, semantic(), top_k=1)
    assert result["candidates"]
