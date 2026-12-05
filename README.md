# Mashti Network

Android client branding/build workspace based on [GFW-knocker/MahsaNG](https://github.com/GFW-knocker/MahsaNG).

## Build

Run the **Build Mashti Network APK** workflow from the Actions tab (or push to `main`). If the upstream MahsaNG source requires components that are not present in its public repository, the workflow will fail; see the upstream project's build notes before distributing any APK.

## Current status

- App label: Mashti Network
- Android application ID: `com.mashti.network`
- Build source: MahsaNG, checked out at build time
- Subscription URL: intentionally not committed to this public repository. The app-side managed-subscription integration still needs to be implemented and tested; setting a URL alone does not make the app load or lock a subscription.

## Important

This project is not affiliated with the upstream MahsaNG or v2rayNG maintainers. Review upstream licenses and notices before redistribution. A subscription cannot be made tamper-proof on a device controlled by its user.
