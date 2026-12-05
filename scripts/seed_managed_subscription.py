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

print("Mashti Network managed subscription patch applied.")
