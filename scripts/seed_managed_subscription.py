#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1]) / "V2rayNG/app/src/main/java/com/v2ray/ang"
gradle_file = Path(sys.argv[1]) / "V2rayNG/app/build.gradle.kts"
gradle_text = gradle_file.read_text()
needle = "    compileSdk = 37"
if gradle_text.count(needle) != 1:
    raise SystemExit("Could not pin Android NDK version")
gradle_file.write_text(gradle_text.replace(needle, needle + '\n    ndkVersion = "30.0.16248370"', 1))
url = "https://myket.onthewifi.com:2096/sub/jic5s4oe16qi2okb"

(root / "ManagedSubscription.kt").write_text(
    'package com.v2ray.ang\n\nobject ManagedSubscription {\n'
    '    const val ID = "mashti-network-managed-subscription"\n'
    f'    const val URL = "{url}"\n'
    '}\n'
)

def once(path, old, new):
    s = path.read_text()
    if s.count(old) != 1:
        raise SystemExit(f"Expected one patch point in {path}: {old[:80]!r}")
    path.write_text(s.replace(old, new, 1))

p = root / "AngApplication.kt"
s = p.read_text()
s = s.replace("import com.v2ray.ang.handler.MmkvManager",
              "import com.v2ray.ang.handler.MmkvManager\nimport com.v2ray.ang.dto.entities.SubscriptionItem")
p.write_text(s)
once(p, "        MmkvManager.initialize(this)",
"""        MmkvManager.initialize(this)
        if (MmkvManager.decodeSubscription(ManagedSubscription.ID) == null) {
            MmkvManager.encodeSubscription(
                ManagedSubscription.ID,
                SubscriptionItem(
                    remarks = "Mashti Network",
                    url = ManagedSubscription.URL,
                    enabled = true,
                    autoUpdate = true,
                    updateInterval = 360L,
                )
            )
        }""")

p = root / "handler/MmkvManager.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig.DEFAULT_SUBSCRIPTION_ID",
    "import com.v2ray.ang.AppConfig.DEFAULT_SUBSCRIPTION_ID\nimport com.v2ray.ang.ManagedSubscription")
p.write_text(s)
once(p, "    fun removeSubscription(subid: String) {",
    "    fun removeSubscription(subid: String) {\n        if (subid == ManagedSubscription.ID) return")

p = root / "ui/subscription/SubscriptionsViewModel.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig",
    "import com.v2ray.ang.AppConfig\nimport com.v2ray.ang.ManagedSubscription")
p.write_text(s)
once(p, "    fun remove(subId: String): Boolean {",
    "    fun remove(subId: String): Boolean {\n        if (subId == ManagedSubscription.ID) return false")
once(p, "    fun update(subId: String, item: SubscriptionItem) {",
    "    fun update(subId: String, item: SubscriptionItem) {\n        if (subId == ManagedSubscription.ID) return")

p = root / "ui/subscription/SubSettingActivity.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig",
    "import com.v2ray.ang.AppConfig\nimport com.v2ray.ang.ManagedSubscription")
p.write_text(s)
old = """                                    IconButton(onClick = { onEditSub(subCache.guid) }) {
                                        Icon(
                                            painter = painterResource(R.drawable.ic_edit_24dp),
                                            contentDescription = stringResource(R.string.acc_edit)
                                        )
                                    }
                                    IconButton(onClick = {
                                        if (confirmRemove) removeTarget = SubscriptionDeleteTarget(subCache.guid, subCache.subscription.remarks)
                                        else onRemoveSub(subCache.guid)
                                    }) {
                                        Icon(
                                            painter = painterResource(R.drawable.ic_delete_24dp),
                                            contentDescription = stringResource(R.string.acc_delete)
                                        )
                                    }"""
new = """                                    if (subCache.guid != ManagedSubscription.ID) {
                                        IconButton(onClick = { onEditSub(subCache.guid) }) {
                                            Icon(
                                                painter = painterResource(R.drawable.ic_edit_24dp),
                                                contentDescription = stringResource(R.string.acc_edit)
                                            )
                                        }
                                        IconButton(onClick = {
                                            if (confirmRemove) removeTarget = SubscriptionDeleteTarget(subCache.guid, subCache.subscription.remarks)
                                            else onRemoveSub(subCache.guid)
                                        }) {
                                            Icon(
                                                painter = painterResource(R.drawable.ic_delete_24dp),
                                                contentDescription = stringResource(R.string.acc_delete)
                                            )
                                        }
                                    }"""
once(p, old, new)
once(p, "                                    modifier = Modifier.scale(0.7f),",
    "                                    enabled = subCache.guid != ManagedSubscription.ID,\n                                    modifier = Modifier.scale(0.7f),")

p = root / "ui/subscription/SubEditActivity.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig",
    "import com.v2ray.ang.AppConfig\nimport com.v2ray.ang.ManagedSubscription")
p.write_text(s)
once(p, "    private fun saveServer(subItem: SubscriptionItem): Boolean {",
    "    private fun saveServer(subItem: SubscriptionItem): Boolean {\n        if (editSubId == ManagedSubscription.ID) return false")
once(p, "    private fun deleteServer(): Boolean {",
    "    private fun deleteServer(): Boolean {\n        if (editSubId == ManagedSubscription.ID) return false")


# Mashti Network visual identity, About links, and subscription naming defaults.
theme = root / "ui/compose/Theme.kt"
theme_text = theme.read_text()
dark_start = theme_text.index("private val DarkColor = darkColorScheme(")
dark_end = theme_text.index("\n)\n", dark_start) + 3
dark = theme_text[dark_start:dark_end]
palette = {
    "0xFF22D3EE": "0xFFA78BFA",
    "0xFF042F2E": "0xFF160B2E",
    "0xFF155E75": "0xFF5B21B6",
    "0xFFCFFAFE": "0xFFEDE9FE",
    "0xFFFBBF24": "0xFF38BDF8",
    "0xFF422006": "0xFF082F49",
    "0xFF92400E": "0xFF1E40AF",
    "0xFFFFEDD5": "0xFFDBEAFE",
    "0xFF5EEAD4": "0xFF67E8F9",
    "0xFF042F2E": "0xFF082F49",
    "0xFF115E59": "0xFF164E63",
    "0xFFCCFBF1": "0xFFCFFAFE",
    "0xFFFFB4AB": "0xFFFFB4AB",
    "0xFF93000A": "0xFF93000A",
    "0xFF690005": "0xFF690005",
    "0xFFFFDAD6": "0xFFFFDAD6",
    "0xFF071018": "0xFF080817",
    "0xFFE4EEF2": "0xFFF4F0FF",
    "0xFF0C1822": "0xFF11102B",
    "0xFF24343C": "0xFF302B52",
    "0xFFC5D2D8": "0xFFD8D4F0",
    "0xFF8AA0AA": "0xFF938BB8",
    "0xFF2C3E48": "0xFF29234A",
    "0xFF102027": "0xFF17132E",
    "0xFF050B10": "0xFF070613",
    "0xFF0A141C": "0xFF0D0B20",
    "0xFF10202C": "0xFF171432",
    "0xFF172834": "0xFF201B42",
    "0xFF1E3140": "0xFF2A2454",
}
for old, new in palette.items():
    dark = dark.replace(old, new)
theme_text = theme_text[:dark_start] + dark + theme_text[dark_end:]
# The active connection button and semantic highlights follow the violet/cyan identity.
theme_text = theme_text.replace("val colorFabActive = Color(0xFF22D3EE)", "val colorFabActive = Color(0xFFA78BFA)")
theme.write_text(theme_text)

app_config = root / "AppConfig.kt"
config_text = app_config.read_text()
config_text = config_text.replace(
    'const val APP_URL = "$GITHUB_URL/alireza-spec/v2rayNG-Core"',
    'const val APP_URL = "$GITHUB_URL/chloe312s/app"'
)
config_text = config_text.replace(
    'const val APP_ISSUES_URL = "$APP_URL/issues"',
    'const val APP_ISSUES_URL = "$APP_URL/issues"'
)
config_text = config_text.replace(
    'const val APP_PRIVACY_POLICY = "$GITHUB_RAW_URL/alireza-spec/v2rayNG-Core/master/CR.md"',
    'const val APP_PRIVACY_POLICY = "https://github.com/chloe312s/app/blob/main/PRIVACY.md"'
)
config_text = config_text.replace(
    'const val TG_CHANNEL_URL = "https://t.me/github_2dust"',
    'const val TG_CHANNEL_URL = "https://t.me/MashtiNetwork"'
)
app_config.write_text(config_text)

strings = Path(sys.argv[1]) / "V2rayNG/app/src/main/res/values/strings.xml"
strings_text = strings.read_text()
strings_text = strings_text.replace(
    '<string name="app_tagline" translatable="false">Xray · VLESS · Reality</string>',
    '<string name="app_tagline" translatable="false">Fast · Reliable · Secure</string>'
)
strings_text = strings_text.replace(
    '<string name="title_upstream">Based on v2rayNG</string>',
    '<string name="title_upstream">Open-source foundation &amp; attribution</string>'
)
strings_text = strings_text.replace('<string name="title_about">About</string>', '<string name="title_about">About Mashti Network</string>')
strings_text = strings_text.replace('<string name="title_pref_feedback">Feedback</string>', '<string name="title_pref_feedback">Contact &amp; Support</string>')
strings_text = strings_text.replace('<string name="title_source_code">Source code</string>', '<string name="title_source_code">Mashti Network source code</string>')
strings_text = strings_text.replace(
    '<string name="title_tg_channel">Join Mashti Network on Telegram</string>',
    '<string name="title_tg_channel">Join Mashti Network on Telegram</string>'
)
strings.write_text(strings_text)

sub_edit = root / "ui/subscription/SubEditActivity.kt"
sub_text = sub_edit.read_text()
once(sub_edit, '    var remarks by rememberSaveable { mutableStateOf(initial.remarks.orEmpty()) }',
     '    var remarks by rememberSaveable { mutableStateOf(initial.remarks.takeIf { it.isNotBlank() } ?: if (editSubId.isEmpty()) "Mashti Network" else "") }')

print("Mashti Network branding, Telegram, theme, and subscription defaults applied.")


# Keep the visual redesign in the generated Android checkout on every APK build.
import runpy
runpy.run_path(str(Path(__file__).with_name("apply_premium_ui.py")))
