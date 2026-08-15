from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class TextMetrics:
    width: float
    ascent: float
    descent: float
    line_height: float


class MetricsProvider(Protocol):
    def measure(self, text: str, *, font_family: str, font_size: float, weight: int = 400) -> TextMetrics:
        ...


class HeuristicMetricsProvider:
    """Deterministic fallback used only when real font metrics are unavailable."""

    def measure(self, text: str, *, font_family: str, font_size: float, weight: int = 400) -> TextMetrics:
        units = sum(0.55 if ord(ch) < 128 else 1.0 for ch in text)
        width = units * font_size
        return TextMetrics(
            width=width,
            ascent=font_size * 0.8,
            descent=font_size * 0.2,
            line_height=font_size * 1.2,
        )


def wrap_with_metrics(text: str, max_width: float, *, font_family: str, font_size: float, weight: int, provider: MetricsProvider) -> list[str]:
    """Wrap text by measured width rather than character-count approximation."""
    if not text:
        return [""]

    lines: list[str] = []
    current = ""
    for ch in text:
        if ch == "\n":
            lines.append(current)
            current = ""
            continue

        candidate = current + ch
        metrics = provider.measure(candidate, font_family=font_family, font_size=font_size, weight=weight)
        if current and metrics.width > max_width:
            lines.append(current)
            current = ch
        else:
            current = candidate

    if current or not lines:
        lines.append(current)
    return lines


def text_layout(obj: dict, provider: MetricsProvider) -> dict:
    """Return derived typography state without mutating authored properties."""
    typography = obj["typography"]
    geometry = obj["geometry"]
    lines = wrap_with_metrics(
        obj.get("content", ""),
        geometry["width"],
        font_family=typography.get("font_family", "sans-serif"),
        font_size=typography["font_size"],
        weight=typography.get("weight", 400),
        provider=provider,
    )
    sample = provider.measure(
        "Hg",
        font_family=typography.get("font_family", "sans-serif"),
        font_size=typography["font_size"],
        weight=typography.get("weight", 400),
    )
    requested_line_height = typography.get("line_height")
    line_height = typography["font_size"] * requested_line_height if requested_line_height else sample.line_height
    return {
        "lines": lines,
        "line_count": len(lines),
        "measured_height": len(lines) * line_height,
        "metrics_provider": provider.__class__.__name__,
    }
