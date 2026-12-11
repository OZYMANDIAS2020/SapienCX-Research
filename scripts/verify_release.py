"""Verify release artifacts and machine-readable metadata."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
expected = {
    "papers/paper-001/Paper001.pdf": "2696066680c4f8df0c5d46d2b356ea614c00a4baa1eca90b83b94693fd44b516",
    "papers/paper-002/NGC3109-Rotation-and-Asymmetry.pdf": "e75066cf34771ed379fb71aad197ac3e64d6c0f7f1dc6b79b5177f7a34c7889f",
}
for name, digest in expected.items():
    path = ROOT / name
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != digest:
        raise SystemExit(f"Digest mismatch: {name}: {actual}")

catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
if len(catalog.get("publications", [])) != 2:
    raise SystemExit("Catalog must contain exactly two current publications")
if list((ROOT / "papers").rglob("*.zip")):
    raise SystemExit("Supplement archives must be linked, not mirrored")
print("PASS: 2 manuscript digests, catalog, and supplement boundary verified.")
