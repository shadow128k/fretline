"""Fretline backend: serves a song pack's clonehero_markers.json (star power / solo ranges).

Pack resolution follows the same pattern as the Karaoke Highway plugin: the pak
is resolved inside the DLC dir and unpacked into the shared sloppak cache, so
the side-file is readable as a plain file.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from fastapi import FastAPI
from fastapi.responses import JSONResponse

_get_dlc_dir = None
SLOPPAK_CACHE_DIR: Path | None = None


def _read_manifest(source_dir: Path) -> dict:
    for name in ("manifest.yaml", "manifest.yml"):
        p = source_dir / name
        if p.exists():
            try:
                data = yaml.safe_load(p.read_text(encoding="utf-8"))
            except Exception:
                return {}
            return data if isinstance(data, dict) else {}
    return {}


def _resolve_sloppak(filename: str):
    import sloppak as sloppak_mod

    if not filename:
        return None
    dlc = _get_dlc_dir() if _get_dlc_dir else None
    if not dlc:
        return None
    dlc_root = Path(dlc).resolve()
    dlc_path = (dlc_root / filename).resolve()
    if not dlc_path.is_relative_to(dlc_root) or not dlc_path.exists():
        return None
    if not sloppak_mod.is_sloppak(dlc_path):
        return None
    source_dir = sloppak_mod.resolve_source_dir(filename, dlc, SLOPPAK_CACHE_DIR)
    return source_dir, _read_manifest(source_dir)


def setup(app: FastAPI, context: dict):
    global _get_dlc_dir, SLOPPAK_CACHE_DIR

    _get_dlc_dir = context["get_dlc_dir"]
    get_cache = context.get("get_sloppak_cache_dir", lambda: None)
    SLOPPAK_CACHE_DIR = get_cache()
    if SLOPPAK_CACHE_DIR is None:
        static_dir = Path(os.environ.get("STATIC_DIR", "/app/static"))
        SLOPPAK_CACHE_DIR = static_dir / "sloppak_cache"

    @app.get("/api/plugins/fretline/markers")
    def fretline_markers(filename: str = ""):
        """The pack's clonehero_markers.json, or 404 when the song has none."""
        try:
            resolved = _resolve_sloppak(filename)
        except Exception:
            resolved = None
        if resolved is None:
            return JSONResponse({"error": "Not a feedpak"}, 404)
        source_dir, manifest = resolved
        rel = manifest.get("x_clonehero_markers") or "clonehero_markers.json"
        root = source_dir.resolve()
        p = (root / str(rel)).resolve()
        if not p.is_relative_to(root) or not p.is_file():
            return JSONResponse({"error": "No markers in this pak"}, 404)
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return JSONResponse({"error": "Bad markers file"}, 404)
        return data
