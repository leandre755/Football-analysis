"""Isolated font and club-crest I/O loader with local disk cache for coupon rendering."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path

from PIL import Image, ImageFont
from scrapling.fetchers import Fetcher

_FONT_CANDIDATES: dict[str, tuple[str, ...]] = {
    "regular": (
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ),
    "medium": (
        r"C:\Windows\Fonts\seguisb.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
    "bold": (
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
}


def load_ui_font(weight: str, size_px: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load a crisp TrueType UI font at the given pixel size."""
    candidates = _FONT_CANDIDATES.get(weight, _FONT_CANDIDATES["regular"])
    for path_str in candidates:
        path = Path(path_str)
        if path.is_file():
            return ImageFont.truetype(str(path), size=size_px)
    return ImageFont.load_default()


def _resolve_logo_urls(spec: str) -> list[str]:
    """Expand shorthand 1xBet/FotMob logo identifiers or URLs into candidate HTTP URLs."""
    trimmed = spec.strip()
    if trimmed.startswith(("http://", "https://")):
        return [trimmed]
    if trimmed.startswith("fotmob:"):
        tid = trimmed.split(":", 1)[1].strip()
        return [f"https://images.fotmob.com/image_resources/logo/teamlogo/{tid}.png"]
    if trimmed.startswith("1xbet:"):
        fname = trimmed.split(":", 1)[1].strip()
        return [f"https://v2l.cdnsfree.com/sfiles/logo_teams/{fname}"]
    if trimmed.isdigit():
        return [
            f"https://images.fotmob.com/image_resources/logo/teamlogo/{trimmed}.png",
            f"https://v2l.cdnsfree.com/sfiles/logo_teams/{trimmed}.png",
        ]
    if trimmed.lower().endswith(".png") and not Path(trimmed).exists():
        return [f"https://v2l.cdnsfree.com/sfiles/logo_teams/{trimmed}"]
    return []


def load_club_crest(
    logo_spec: str | None,
    *,
    cache_dir: Path | None = None,
    timeout_seconds: int = 8,
) -> Image.Image | None:
    """Load a club crest RGBA image from a local path, cache, or remote CDN with timeout."""
    if not logo_spec or not logo_spec.strip():
        return None
    trimmed = logo_spec.strip()
    local_candidate = Path(trimmed)
    if local_candidate.is_file():
        try:
            return Image.open(local_candidate).convert("RGBA")
        except OSError:
            return None

    urls = _resolve_logo_urls(trimmed)
    if not urls:
        return None

    digest = hashlib.sha256(trimmed.encode("utf-8")).hexdigest()[:16]
    cached_file = (cache_dir / f"crest_{digest}.png") if cache_dir is not None else None
    if cached_file is not None and cached_file.is_file():
        try:
            return Image.open(cached_file).convert("RGBA")
        except OSError:
            pass

    for url in urls:
        try:
            resp = Fetcher.get(
                url,
                timeout=timeout_seconds,
                retries=1,
                stealthy_headers=True,
                impersonate="chrome",
                follow_redirects="safe",
            )
            status = int(getattr(resp, "status", 0) or 0)
            body = getattr(resp, "body", b"")
            if status == 200 and body:
                img = Image.open(io.BytesIO(body)).convert("RGBA")
                if cached_file is not None:
                    cached_file.parent.mkdir(parents=True, exist_ok=True)
                    img.save(cached_file, format="PNG")
                return img
        except Exception:
            continue
    return None


def fit_crest_square(crest: Image.Image, box_px: int) -> Image.Image:
    """Fit a club crest inside a square box with optical boost for ultra-wide badges."""
    alpha = crest.getchannel("A")
    bbox = alpha.getbbox()
    cropped = crest.crop(bbox) if bbox is not None else crest
    w, h = cropped.size
    max_w = round(box_px * 1.16) if (h > 0 and w / h > 1.45) else box_px
    canvas = Image.new("RGBA", (max_w, box_px), (0, 0, 0, 0))
    if w <= 0 or h <= 0:
        return canvas
    scale = min(max_w / w, box_px / h)
    nw = max(1, round(w * scale))
    nh = max(1, round(h * scale))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = (max_w - nw) // 2
    oy = (box_px - nh) // 2
    canvas.alpha_composite(resized, (ox, oy))
    return canvas
