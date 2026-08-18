from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Any, Protocol


@dataclass
class AssetCandidate:
    id: str
    provider: str
    uri: str | None
    width: int | None = None
    height: int | None = None
    license: str | None = None
    provenance: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class AssetProvider(Protocol):
    name: str

    def resolve(self, asset_brief: dict[str, Any]) -> list[AssetCandidate]:
        """Return candidates without mutating the DAM state."""
        ...


class UserAssetProvider:
    name = "user-provided"

    def resolve(self, asset_brief: dict[str, Any]) -> list[AssetCandidate]:
        source = asset_brief.get("source_asset")
        if not source:
            return []
        return [AssetCandidate(
            id="primary-visual-user-1",
            provider=self.name,
            uri=source,
            provenance={"source": "creative-brief", "preserve": True},
        )]


def evaluate_metadata_suitability(candidate: AssetCandidate, visual_plan: dict[str, Any]) -> dict[str, Any]:
    """Evaluate only what metadata can support; pixel semantics remain unknown."""
    requirements = visual_plan.get("pattern_requirements", {}).get("requirements", [])
    axes: dict[str, Any] = {}
    unknowns: list[str] = []

    if candidate.width and candidate.height:
        ratio = candidate.width / candidate.height if candidate.height else None
        axes["aspect_ratio"] = round(ratio, 3) if ratio is not None else None
        if "crop-tolerant-to-large-background-region" in requirements:
            axes["background-crop-metadata"] = 1.0 if ratio and ratio >= 0.8 else 0.6
        if "crop-tolerant-to-column-region" in requirements:
            axes["column-crop-metadata"] = 1.0 if ratio and 0.6 <= ratio <= 1.6 else 0.6
    else:
        unknowns.append("image dimensions are unavailable")

    for requirement in requirements:
        if requirement in {
            "supports-text-overlay",
            "usable-contrast-or-negative-space-for-headline",
            "subject-remains-legible-under-overlay",
            "strong-independent-hero",
            "visual-balance-with-text-column",
        }:
            unknowns.append(f"{requirement} requires pixel/semantic evaluation")

    return {
        "candidate": candidate.to_dict(),
        "axes": axes,
        "unknowns": list(dict.fromkeys(unknowns)),
        "policy": "metadata suitability is partial; do not infer pixel/semantic qualities from dimensions alone",
    }


def bind_asset(model: dict[str, Any], candidate: AssetCandidate, object_id: str = "hero") -> dict[str, Any]:
    """Bind an explicitly selected asset candidate to a DAM object."""
    import copy
    revised = copy.deepcopy(model)
    obj = next(o for o in revised.get("objects", []) if o.get("id") == object_id)
    obj["asset"] = candidate.uri
    obj["asset_binding"] = {
        "candidate_id": candidate.id,
        "provider": candidate.provider,
        "license": candidate.license,
        "provenance": candidate.provenance,
    }
    if candidate.width and candidate.height:
        obj["asset_metadata"] = {"width": candidate.width, "height": candidate.height}
    return revised
