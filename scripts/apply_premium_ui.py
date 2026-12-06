#!/usr/bin/env python3
"""Apply Mashti Network's premium Compose dashboard to the checked-out Android client."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: apply_premium_ui.py <upstream-directory>")

root = Path(sys.argv[1])
app = root / "V2rayNG/app/src/main/java/com/v2ray/ang"
ui_dir = Path(__file__).parent / "mashti_ui"

def copy_ui(source_name: str, target: Path) -> None:
    source = ui_dir / source_name
    if not source.is_file():
        raise SystemExit(f"Premium UI source is missing: {source}")
    target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")

copy_ui("MainBottomBar.kt", app / "ui/main/MainBottomBar.kt")
copy_ui("PremiumDashboardHero.kt", app / "ui/main/PremiumDashboardHero.kt")

# Place the custom connection hero above the existing, fully functional server browser.
main_screen = app / "ui/main/MainScreen.kt"
main_source = main_screen.read_text(encoding="utf-8")
if "PremiumDashboardHero(" not in main_source:
    marker = "if (groups.size > 1) {"
    if marker not in main_source:
        raise SystemExit("Could not locate the main dashboard insertion point")
    if "import androidx.compose.foundation.layout.Box\\n" not in main_source:
        main_source = main_source.replace(
            "import androidx.compose.foundation.layout.Column\\n",
            "import androidx.compose.foundation.layout.Box\\nimport androidx.compose.foundation.layout.Column\\nimport androidx.compose.foundation.layout.fillMaxWidth\\nimport androidx.compose.ui.Alignment\\n"
        )
    hero = """Box(
                    modifier = Modifier.fillMaxWidth(),
                    contentAlignment = Alignment.Center
                ) {
                    PremiumDashboardHero(
                        displayText = displayText,
                        isRunning = isRunning,
                        onConnect = { onAction(MainAction.ToggleService) }
                    )
                }
                """
    main_source = main_source.replace(marker, hero + marker, 1)
main_screen.write_text(main_source, encoding="utf-8")

# Rebuild the upstream Material 3 palette around the reference's near-black/neon-lime look.
theme = app / "ui/compose/Theme.kt"
source = theme.read_text(encoding="utf-8")
palette = {
    "0xFF0E7490": "0xFFD7FF00",
    "0xFFCFFAFE": "0xFFF0F5D6",
    "0xFF083344": "0xFF303A12",
    "0xFFB45309": "0xFFB7D900",
    "0xFFFFEDD5": "0xFFEAF2B8",
    "0xFF431407": "0xFF27300B",
    "0xFF0F766E": "0xFF667A00",
    "0xFFCCFBF1": "0xFFEAF2B8",
    "0xFF042F2E": "0xFF171A08",
    "0xFFF4F7F8": "0xFFF7F8F0",
    "0xFF102027": "0xFF171A0C",
    "0xFFF8FBFC": "0xFFFCFDF6",
    "0xFFD7E3E8": "0xFFE4E8D5",
    "0xFF3D4C54": "0xFF444A32",
    "0xFF6D7C84": "0xFF747A61",
    "0xFFC5D2D8": "0xFFD8DEC1",
    "0xFF24343C": "0xFF30351E",
    "0xFFE7F2F6": "0xFFF1F4E2",
    "0xFF67E8F9": "0xFFE4FF4D",
    "0xFF22D3EE": "0xFFD7FF00",
    "0xFF155E75": "0xFF526500",
    "0xFF422006": "0xFF26300A",
    "0xFF92400E": "0xFF475500",
    "0xFF115E59": "0xFF526500",
    "0xFF071018": "0xFF080A05",
    "0xFFE4EEF2": "0xFFF1F4E2",
    "0xFF0C1822": "0xFF10120A",
    "0xFF8AA0AA": "0xFF9BA184",
    "0xFF2C3E48": "0xFF282D18",
    "0xFF050B10": "0xFF070805",
    "0xFF0A141C": "0xFF0D0F08",
    "0xFF10202C": "0xFF171A0C",
    "0xFF172834": "0xFF202411",
    "0xFF1E3140": "0xFF2A3017",
}
for old, new in palette.items():
    source = source.replace(old, new)
# The branding step runs first and may already have converted upstream colors to violet.
for old, new in {
    "0xFFA78BFA": "0xFFD7FF00",
    "0xFF160B2E": "0xFF171A08",
    "0xFF5B21B6": "0xFF526500",
    "0xFFDBEAFE": "0xFFEAF2B8",
    "0xFF38BDF8": "0xFFB7D900",
    "0xFF082F49": "0xFF26300A",
    "0xFF1E40AF": "0xFF475500",
    "0xFF080817": "0xFF080A05",
    "0xFFF4F0FF": "0xFFF1F4E2",
    "0xFF11102B": "0xFF10120A",
    "0xFF302B52": "0xFF30351E",
    "0xFFD8D4F0": "0xFFD8DEC1",
    "0xFF938BB8": "0xFF9BA184",
    "0xFF29234A": "0xFF282D18",
    "0xFF17132E": "0xFF171A0C",
    "0xFF070613": "0xFF070805",
    "0xFF0D0B20": "0xFF0D0F08",
    "0xFF171432": "0xFF171A0C",
    "0xFF201B42": "0xFF202411",
    "0xFF2A2454": "0xFF2A3017",
}.items():
    source = source.replace(old, new)
source = source.replace("Color(0xFF9C9C9C)", "Color(0xFF747A61)")
source = source.replace("Color(0xFF646464)", "Color(0xFF444A32)")
# Match the reference's deep navy / electric-blue palette.
for old, new in {
    "0xFFD7FF00": "0xFF526BFF",
    "0xFFB7D900": "0xFF7187FF",
    "0xFF526500": "0xFF4057D6",
    "0xFFE4FF4D": "0xFFB7C4FF",
}.items():
    source = source.replace(old, new)
theme.write_text(source, encoding="utf-8")
print("Applied Mashti neon dashboard, connection hero, and Compose theme.")

# Give the existing server browser premium, readable cards without changing its
# selection, reordering, ping, edit, share, or delete behavior.
server_list = app / "ui/main/MainServerPager.kt"
server_source = server_list.read_text(encoding="utf-8")
if "import androidx.compose.animation.animateContentSize" not in server_source:
    server_source = server_source.replace(
        "import androidx.compose.foundation.background\\n",
        "import androidx.compose.animation.animateContentSize\\nimport androidx.compose.foundation.background\\n"
    )
if "RoundedCornerShape(20.dp)" not in server_source:
    server_source = server_source.replace(
        "import androidx.compose.foundation.border\n",
        "import androidx.compose.foundation.border\n"
    ) if "import androidx.compose.foundation.border\n" in server_source else server_source.replace(
        "import androidx.compose.foundation.background\n",
        "import androidx.compose.foundation.background\nimport androidx.compose.foundation.border\n"
    )
    server_source = server_source.replace(
        "import androidx.compose.foundation.shape.CircleShape\n",
        "import androidx.compose.foundation.shape.CircleShape\nimport androidx.compose.foundation.shape.RoundedCornerShape\n"
    )
    server_source = server_source.replace(
        """        modifier = Modifier
            .fillMaxWidth()
            .height(IntrinsicSize.Min)
            .semantics {""",
        """        modifier = Modifier
            .padding(horizontal = 12.dp, vertical = 4.dp)
            .animateContentSize()
            .clip(RoundedCornerShape(20.dp))
            .background(
                if (isSelected) MaterialTheme.colorScheme.primary.copy(alpha = 0.10f)
                else MaterialTheme.colorScheme.surfaceContainerLow
            )
            .border(
                1.dp,
                if (isSelected) MaterialTheme.colorScheme.primary.copy(alpha = 0.55f)
                else MaterialTheme.colorScheme.outlineVariant.copy(alpha = 0.35f),
                RoundedCornerShape(20.dp)
            )
            .fillMaxWidth()
            .height(IntrinsicSize.Min)
            .semantics {""",
        1
    )
    server_list.write_text(server_source, encoding="utf-8")

# Use adaptive columns: narrow phones remain readable while tablets expand naturally.
server_source = server_list.read_text(encoding="utf-8")
server_source = server_source.replace("GridCells.Fixed(2)", "GridCells.Adaptive(minSize = 280.dp)")
server_list.write_text(server_source, encoding="utf-8")

# Match settings rows and the navigation drawer to the same soft-glass card system.
settings_items = app / "ui/compose/SettingsItem.kt"
settings_source = settings_items.read_text(encoding="utf-8")
if "RoundedCornerShape(18.dp)" not in settings_source:
    settings_source = settings_source.replace(
        "import androidx.compose.foundation.clickable\n",
        "import androidx.compose.foundation.clickable\nimport androidx.compose.foundation.background\nimport androidx.compose.foundation.shape.RoundedCornerShape\nimport androidx.compose.ui.draw.clip\n"
    )
    settings_source = settings_source.replace(
        """        modifier = modifier
            .fillMaxWidth()
            .then(if (onClick != null) Modifier.clickable(enabled = enabled, onClick = onClick) else Modifier)
            .padding(16.dp),""",
        """        modifier = modifier
            .fillMaxWidth()
            .padding(horizontal = 12.dp, vertical = 3.dp)
            .clip(RoundedCornerShape(18.dp))
            .background(MaterialTheme.colorScheme.surfaceContainerLow)
            .then(if (onClick != null) Modifier.clickable(enabled = enabled, onClick = onClick) else Modifier)
            .padding(16.dp),""",
        1
    )
    settings_items.write_text(settings_source, encoding="utf-8")

drawer = app / "ui/main/MainDrawer.kt"
drawer_source = drawer.read_text(encoding="utf-8")
drawer_source = drawer_source.replace(
    "color = MaterialTheme.colorScheme.surfaceContainer",
    "color = Color(0xFF10120A)"
)
if "import androidx.compose.ui.graphics.Color\n" not in drawer_source:
    drawer_source = drawer_source.replace(
        "import androidx.compose.ui.graphics.BlendMode\n",
        "import androidx.compose.ui.graphics.BlendMode\nimport androidx.compose.ui.graphics.Color\n"
    )
drawer.write_text(drawer_source, encoding="utf-8")


# Ensure imports required by the injected Compose UI exist in every fresh upstream checkout.
def ensure_import(path: Path, import_line: str) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    if import_line not in lines:
        lines.insert(1, import_line)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

ensure_import(app / "ui/main/MainScreen.kt", "import androidx.compose.foundation.layout.Box")
ensure_import(app / "ui/main/MainScreen.kt", "import androidx.compose.foundation.layout.fillMaxWidth")
ensure_import(app / "ui/main/MainScreen.kt", "import androidx.compose.ui.Alignment")
ensure_import(app / "ui/main/MainServerPager.kt", "import androidx.compose.animation.animateContentSize")
ensure_import(app / "ui/main/PremiumDashboardHero.kt", "import androidx.compose.foundation.layout.height")
