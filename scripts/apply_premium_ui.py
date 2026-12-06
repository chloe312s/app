#!/usr/bin/env python3
"""Apply Mashti Network's premium Compose theme to the checked-out Android client."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: apply_premium_ui.py <upstream-directory>")

root = Path(sys.argv[1])
app = root / "V2rayNG/app/src/main/java/com/v2ray/ang"
bottom_bar = Path(__file__).parent / "mashti_ui/MainBottomBar.kt"
target = app / "ui/main/MainBottomBar.kt"
if not bottom_bar.is_file() or not target.is_file():
    raise SystemExit("Premium UI source or upstream MainBottomBar.kt is missing")
target.write_text(bottom_bar.read_text(encoding="utf-8"), encoding="utf-8")

theme = app / "ui/compose/Theme.kt"
source = theme.read_text(encoding="utf-8")
palette = {
    "0xFF0E7490": "0xFF6D28D9",
    "0xFFCFFAFE": "0xFFEDE9FE",
    "0xFF083344": "0xFF2E1065",
    "0xFFB45309": "0xFF0891B2",
    "0xFFFFEDD5": "0xFFCFFAFE",
    "0xFF431407": "0xFF164E63",
    "0xFF0F766E": "0xFF0F766E",
    "0xFFCCFBF1": "0xFFCCFBF1",
    "0xFF042F2E": "0xFF042F2E",
    "0xFFF4F7F8": "0xFFF7F5FF",
    "0xFF102027": "0xFF171329",
    "0xFFF8FBFC": "0xFFFCFAFF",
    "0xFFD7E3E8": "0xFFE9E2F8",
    "0xFF3D4C54": "0xFF51466B",
    "0xFF6D7C84": "0xFF817493",
    "0xFFC5D2D8": "0xFFD9D0EA",
    "0xFF24343C": "0xFF29213D",
    "0xFFE7F2F6": "0xFFF3EEFF",
    "0xFF67E8F9": "0xFFBDA8FF",
    "0xFF22D3EE": "0xFF42D9E8",
    "0xFF155E75": "0xFF4C3695",
    "0xFF422006": "0xFF083344",
    "0xFF92400E": "0xFF164E63",
    "0xFF115E59": "0xFF115E59",
    "0xFF071018": "0xFF090816",
    "0xFFE4EEF2": "0xFFF0ECFA",
    "0xFF0C1822": "0xFF121020",
    "0xFF8AA0AA": "0xFF9B8CB8",
    "0xFF2C3E48": "0xFF302744",
    "0xFF050B10": "0xFF070610",
    "0xFF0A141C": "0xFF0D0B19",
    "0xFF10202C": "0xFF171329",
    "0xFF172834": "0xFF211A35",
    "0xFF1E3140": "0xFF2A2144",
}
for old, new in palette.items():
    source = source.replace(old, new)
source = source.replace("Color(0xFF9C9C9C)", "Color(0xFF8B7DB1)")
source = source.replace("Color(0xFF646464)", "Color(0xFF51466B)")
theme.write_text(source, encoding="utf-8")
print("Applied Mashti premium Compose UI.")
