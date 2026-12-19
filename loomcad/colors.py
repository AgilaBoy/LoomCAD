import math

# Standard DIN 47002 / IEC 60757 Automotive Color Codes -> RGB (0.0 - 1.0)
COLOR_MAP = {
    "BK": (0.12, 0.12, 0.12),  # Black / Schwarz
    "SW": (0.12, 0.12, 0.12),
    "BN": (0.45, 0.25, 0.10),  # Brown / Braun
    "BR": (0.45, 0.25, 0.10),
    "RD": (0.85, 0.12, 0.12),  # Red / Rot
    "RT": (0.85, 0.12, 0.12),
    "OG": (0.95, 0.45, 0.05),  # Orange
    "OR": (0.95, 0.45, 0.05),
    "YE": (0.95, 0.85, 0.10),  # Yellow / Gelb
    "GE": (0.95, 0.85, 0.10),
    "GN": (0.12, 0.68, 0.22),  # Green / Grün
    "BU": (0.12, 0.35, 0.85),  # Blue / Blau
    "BL": (0.12, 0.35, 0.85),
    "VT": (0.55, 0.20, 0.75),  # Violet / Violett
    "VI": (0.55, 0.20, 0.75),
    "GY": (0.55, 0.55, 0.58),  # Grey / Grau
    "GR": (0.55, 0.55, 0.58),
    "WH": (0.94, 0.94, 0.94),  # White / Weiß
    "WS": (0.94, 0.94, 0.94),
    "PK": (0.95, 0.50, 0.70),  # Pink / Rosa
    "RS": (0.95, 0.50, 0.70),
    "TQ": (0.10, 0.75, 0.75),  # Turquoise / Türkis
}


def parse_color_rgb(color_code: str):
    if not color_code:
        return (0.6, 0.6, 0.6)
    primary = str(color_code).split("/")[0].strip().upper()
    return COLOR_MAP.get(primary, (0.6, 0.6, 0.6))


def gauge_to_outer_radius_mm(gauge_str) -> float:
    """Estimate FLRY outer radius in mm from cross-section (e.g. '1.0 mm2' or 0.75)."""
    try:
        cleaned = str(gauge_str).lower().replace("mm2", "").replace("mm²", "").strip()
        area = float(cleaned)
        copper_r = math.sqrt(area / math.pi)
        insulation_wall = 0.35 if area <= 1.0 else 0.45
        return round(copper_r + insulation_wall, 3)
    except Exception:
        return 0.95
