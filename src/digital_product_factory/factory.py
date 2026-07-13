"""Core product-pack generation API."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class BriefValidationError(ValueError):
    """Raised when a product brief is incomplete or invalid."""


REQUIRED_TEXT_FIELDS = ("name", "audience", "problem", "format", "promise")


def _clean_text(value: Any, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise BriefValidationError(f"'{field_name}' must be a non-empty string")
    return " ".join(value.split())


def _clean_text_list(value: Any, field_name: str, *, required: bool) -> list[str]:
    if value is None and not required:
        return []
    if not isinstance(value, list) or (required and not value):
        qualifier = "a non-empty" if required else "a"
        raise BriefValidationError(f"'{field_name}' must be {qualifier} list")

    cleaned = [_clean_text(item, field_name) for item in value]
    if required and not cleaned:
        raise BriefValidationError(f"'{field_name}' must contain at least one item")
    return cleaned


def load_brief(path: str | Path) -> dict[str, Any]:
    """Load and validate a product brief from a JSON file."""

    brief_path = Path(path)
    try:
        data = json.loads(brief_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise BriefValidationError(f"Brief file not found: {brief_path}") from exc
    except json.JSONDecodeError as exc:
        raise BriefValidationError(
            f"Brief is not valid JSON: line {exc.lineno}, column {exc.colno}"
        ) from exc

    if not isinstance(data, dict):
        raise BriefValidationError("Brief must be a JSON object")

    normalized: dict[str, Any] = {
        field: _clean_text(data.get(field), field) for field in REQUIRED_TEXT_FIELDS
    }
    normalized["features"] = _clean_text_list(
        data.get("features"), "features", required=True
    )
    normalized["keywords"] = _clean_text_list(
        data.get("keywords", []), "keywords", required=False
    )
    return normalized


def _bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def _render_product_brief(brief: dict[str, Any]) -> str:
    return f"""# {brief['name']} Product Brief

## Audience

{brief['audience']}

## Problem

{brief['problem']}

## Product Format

{brief['format']}

## Core Promise

{brief['promise']}

## Features

{_bullets(brief['features'])}
"""


def _render_store_listing(brief: dict[str, Any]) -> str:
    keyword_section = _bullets(brief["keywords"]) or "- Add validated marketplace keywords"
    return f"""# {brief['name']}

## Short Description

{brief['name']} is a {brief['format']} for {brief['audience']} who need help with {brief['problem']}. It helps them {brief['promise']}.

## What Is Included

{_bullets(brief['features'])}

## Who It Is For

Designed for {brief['audience']}.

## Suggested Keywords

{keyword_section}

## Customer Note

This is a digital product. Review and adapt the generated copy, licensing terms, and marketplace details before publishing.
"""


def _render_launch_checklist(brief: dict[str, Any]) -> str:
    return f"""# {brief['name']} Launch Checklist

- [ ] Review the product brief and confirm the customer problem
- [ ] Create and proofread the final {brief['format']}
- [ ] Verify every promised feature is included
- [ ] Add preview images or mockups
- [ ] Review the store listing for accuracy
- [ ] Confirm pricing, licensing, and refund terms
- [ ] Test the customer download flow
- [ ] Publish the listing
- [ ] Record customer feedback for the next version
"""


def build_product(brief_path: str | Path, output_dir: str | Path) -> list[Path]:
    """Generate a deterministic, review-ready digital-product starter pack."""

    brief = load_brief(brief_path)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    rendered_files = {
        "product-brief.md": _render_product_brief(brief),
        "store-listing.md": _render_store_listing(brief),
        "launch-checklist.md": _render_launch_checklist(brief),
    }
    created_files: list[Path] = []
    for filename, content in rendered_files.items():
        path = destination / filename
        path.write_text(content, encoding="utf-8")
        created_files.append(path)

    manifest = {
        "schema_version": 1,
        "project": brief["name"],
        "generated_files": list(rendered_files),
        "source_brief": str(Path(brief_path)),
    }
    manifest_path = destination / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    created_files.append(manifest_path)
    return created_files
