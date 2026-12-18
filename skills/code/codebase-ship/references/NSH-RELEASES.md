# Releasing an NSH App

How the organization's release rules play out in an NSH app. Facts from NSH's own docs ([Publishing](https://nsh.dev/docs/publish), [Packaging](https://nsh.dev/docs/packaging), [App Updates](https://nsh.dev/docs/app-updates)). When this file and NSH's docs disagree, NSH's docs win and this file is out of date: say so.

- **Two numbers in `nsh.json`.** `version` is what users see (`1.4.0`) and is the release's SemVer version. `build` is a whole number that must grow with every upload to a store, on every platform. CI sets it from the run number (`--build ${{ github.run_number }}`), so `nsh.json` isn't edited for each upload.
- **Choose the `id` with care**: it can't change once an app is in a store (the naming rule is in CONTRIBUTING).
- **Package on each platform's own runner**: iOS and macOS on macOS, Windows on Windows, Linux and Android on Linux. `nsh package --target <platform>` builds the file; `nsh publish <platform>` uploads it to that platform's store.
- **Pin NSH in CI.** Install one fixed NSH version (`native-shell/setup-nsh`), so a release builds with the same NSH every time; `nsh.json`'s `nsh` key states the range the app supports.
- **Signing material lives in CI secrets**, never in the repository: certificates, provisioning profiles, keystores, store API keys, update signing keys (`nsh keygen` writes a `.secret` that stays out of git).
- **Desktop updates** can come from GitHub Releases: `"updater": { "github": "appxshell/<repo>" }` in `nsh.json`, with a `publicKey` so unsigned manifests are refused. The Release's assets are then what installed apps download, so attach only builds made from the tag.
- **What stays manual**: a store's first review, pricing, age ratings, and privacy details are set in each store's console. Uploading to a store is a release step that needs the maintainer's word.
