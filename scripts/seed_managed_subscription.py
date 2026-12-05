#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1]) / "V2rayNG/app/src/main/java/com/v2ray/ang"
url = "https://myket.onthewifi.com:2096/sub/jic5s4oe16qi2okb"

(root / "ManagedSubscription.kt").write_text("""package com.v2ray.ang

object ManagedSubscription {
    const val ID = "mashti-network-managed-subscription"
    const val URL = "${url}"
}
""")

p = root / "AngApplication.kt"
s = p.read_text()
s = s.replace("import com.v2ray.ang.handler.MmkvManager",
              "import com.v2ray.ang.handler.MmkvManager\nimport com.v2ray.ang.dto.entities.SubscriptionItem")
s = s.replace("        MmkvManager.initialize(this)",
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
p.write_text(s)

p = root / "handler/MmkvManager.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig.DEFAULT_SUBSCRIPTION_ID",
    "import com.v2ray.ang.AppConfig.DEFAULT_SUBSCRIPTION_ID\nimport com.v2ray.ang.ManagedSubscription")
s = s.replace("    fun removeSubscription(subid: String) {",
    "    fun removeSubscription(subid: String) {\n        if (subid == ManagedSubscription.ID) return")
p.write_text(s)

p = root / "ui/subscription/SubscriptionsViewModel.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig",
    "import com.v2ray.ang.AppConfig\nimport com.v2ray.ang.ManagedSubscription")
s = s.replace("    fun remove(subId: String): Boolean {",
    "    fun remove(subId: String): Boolean {\n        if (subId == ManagedSubscription.ID) return false")
s = s.replace("    fun update(subId: String, item: SubscriptionItem) {",
    "    fun update(subId: String, item: SubscriptionItem) {\n        if (subId == ManagedSubscription.ID) return")
p.write_text(s)

p = root / "ui/subscription/SubSettingActivity.kt"
s = p.read_text().replace("import com.v2ray.ang.AppConfig",
    "import com.v2ray.ang.AppConfig\nimport com.v2ray.ang.ManagedSubscription")
s = s.replace("                                    IconButton(onClick = { onEditSub(subCache.guid) }) {",
    "                                    if (subCache.guid != ManagedSubscription.ID) {\n                                    IconButton(onClick = { onEditSub(subCache.guid) }) {")
s = s.replace("                                    modifier = Modifier.scale(0.7f),",
    "                                    enabled = subCache.guid != ManagedSubscription.ID,\n                                    modifier = Modifier.scale(0.7f),")
p.write_text(s)

print("Managed subscription seed and UI protections added.")
