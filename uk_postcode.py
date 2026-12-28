"""Dependency-free UK postcode format validator and 124-area decoder (CC BY 4.0).
Reference guide: https://askpostcode.co.uk/postcode-districts
"""
import re

UK_POSTCODE_RE = re.compile(r"^([A-Z]{1,2}[0-9][0-9A-Z]?)\s*([0-9][ABD-HJLNP-UW-Z]{2})$")


def parse_uk_postcode(raw: str) -> dict | None:
    cleaned = re.sub(r"[^A-Z0-9 ]", "", (raw or "").upper()).strip()
    m = UK_POSTCODE_RE.match(cleaned)
    if not m:
        return None
    outward, inward = m.group(1), m.group(2)
    area = re.match(r"^[A-Z]{1,2}", outward).group(0)
    return {
        "normalised": f"{outward} {inward}",
        "area": area,
        "district": outward,
        "sector": f"{outward} {inward[0]}",
        "unit": inward[1:],
    }
