"""Download Google Business photo URLs and save them as WebP files.

Usage:
    python tools/download_google_business_photos.py path\to\photo-urls.json

The input can be:
    - JSON from google-business-photo-url-collector.js
    - a plain .txt file with one URL per line
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Iterable

from PIL import Image


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "original_photos"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0 Safari/537.36"
)


def load_urls(input_path: Path) -> list[str]:
    text = input_path.read_text(encoding="utf-8-sig")

    try:
        payload = json.loads(text)
        if isinstance(payload, dict) and isinstance(payload.get("urls"), list):
            return [str(url).strip() for url in payload["urls"] if str(url).strip()]
        if isinstance(payload, list):
            return [str(url).strip() for url in payload if str(url).strip()]
    except json.JSONDecodeError:
        pass

    url_pattern = re.compile(r"https?://[^\s\"'<>]+")
    return url_pattern.findall(text)


def dedupe_keep_order(urls: Iterable[str]) -> list[str]:
    seen = set()
    unique_urls = []
    for url in urls:
        if url in seen:
            continue
        seen.add(url)
        unique_urls.append(url)
    return unique_urls


def fetch_bytes(url: str, timeout: int) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def image_hash(image_bytes: bytes) -> str:
    return hashlib.sha256(image_bytes).hexdigest()[:16]


def save_webp(image_bytes: bytes, output_path: Path, quality: int) -> None:
    temp_path = output_path.with_suffix(".tmp.webp")
    with Image.open(io.BytesIO(image_bytes)) as image:
        image = image.convert("RGB")
        image.save(temp_path, "WEBP", quality=quality, method=6)
    temp_path.replace(output_path)


def next_output_path(output_dir: Path, prefix: str, index: int, digest: str) -> Path:
    return output_dir / f"{prefix}-{index:03d}-{digest}.webp"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download Google Business photos and convert them to WebP."
    )
    parser.add_argument("input", type=Path, help="JSON/TXT file with image URLs.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Output folder. Default: {DEFAULT_OUTPUT_DIR}",
    )
    parser.add_argument("--quality", type=int, default=88, help="WebP quality, 1-100.")
    parser.add_argument("--timeout", type=int, default=30, help="Download timeout seconds.")
    parser.add_argument(
        "--prefix",
        default="google-business",
        help="Output filename prefix. Default: google-business.",
    )
    args = parser.parse_args()

    input_path = args.input.expanduser().resolve()
    output_dir = args.output_dir.expanduser().resolve()

    if not input_path.exists():
        print(f"Input file not found: {input_path}", file=sys.stderr)
        return 2

    output_dir.mkdir(parents=True, exist_ok=True)

    urls = dedupe_keep_order(load_urls(input_path))
    if not urls:
        print("No image URLs found in the input file.", file=sys.stderr)
        return 2

    existing_hashes = {path.stem.split("-")[-1] for path in output_dir.glob("*.webp")}
    saved = 0
    skipped = 0
    failed = 0

    for url in urls:
        display_index = saved + skipped + failed + 1
        try:
            raw = fetch_bytes(url, args.timeout)
            digest = image_hash(raw)
            if digest in existing_hashes:
                skipped += 1
                print(f"[skip] duplicate {display_index}: {url}")
                continue

            output_path = next_output_path(output_dir, args.prefix, saved + 1, digest)
            save_webp(raw, output_path, args.quality)
            existing_hashes.add(digest)
            saved += 1
            print(f"[save] {output_path}")
        except Exception as exc:  # noqa: BLE001 - keep batch downloads running.
            failed += 1
            print(f"[fail] {display_index}: {url} ({exc})", file=sys.stderr)

    print(
        f"Done. Saved: {saved}. Skipped duplicates: {skipped}. Failed: {failed}. "
        f"Output: {output_dir}"
    )
    return 0 if saved or skipped else 1


if __name__ == "__main__":
    raise SystemExit(main())
