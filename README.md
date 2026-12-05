# Mashti Network

Android VPN client branded **Mashti Network**, powered by Xray, with a dark violet/cyan visual identity.

This app uses the open-source Android client base [v2rayNG-Core](https://github.com/alireza-spec/v2rayNG-Core), itself derived from [2dust/v2rayNG](https://github.com/2dust/v2rayNG). Their licenses and notices are retained. This project is independent and is not affiliated with either upstream project.

## Build APK

1. Open **Actions** in this repository.
2. Select **Build Mashti Network APK**.
3. Run the workflow (or push a commit to `main`).
4. Download the `Mashti-Network-APK` artifact after the workflow completes.

The workflow checks out the Xray Android source and its submodules, builds the native tunnel dependency, fetches the matching Xray Android library, applies Mashti Network branding and the managed subscription, then builds and uploads a signed APK.

## Built-in subscription

On first launch, the app creates a managed subscription named **Mashti Network**. It is enabled and configured to auto-refresh every 6 hours. The managed subscription is protected from accidental removal. Every newly created subscription starts with the editable name **Mashti Network**; users can change that name before saving or later. Existing custom names are preserved.

The current subscription URL is stored in `scripts/seed_managed_subscription.py`. Change it there and run the build again when you want to replace it.

**Privacy note:** the subscription URL is embedded in the installed APK and can be extracted by someone who inspects the app. It is not a secure secret. If access must be protected, the subscription server needs its own authentication or short-lived links.

## Community\n\nTelegram channel: https://t.me/MashtiNetwork\n\n## Package

- App name: `Mashti Network`
- Android application ID: `com.mashti.network`
- Core: Xray

## License and attribution

This project is based on GPL-3.0-licensed upstream code. See the upstream [v2rayNG-Core license](https://github.com/alireza-spec/v2rayNG-Core/blob/master/LICENSE), [v2rayNG project](https://github.com/2dust/v2rayNG), and [Xray-core](https://github.com/XTLS/Xray-core) notices before redistributing builds.
