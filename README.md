# Codex Web GPT 6.2.2 · Browser Smoke fix for Linux x64

**[Download the patched AppImage](https://github.com/Javierg720/codex-chatgpt-web/releases/download/smoke-fix-6.2.2-1/codex-web-gpt-6.2.2-smoke-fix.1-linux-x64.AppImage)** · [Release and checksum](https://github.com/Javierg720/codex-chatgpt-web/releases/tag/smoke-fix-6.2.2-1)

This unofficial Linux x86-64 build fixes Browser Smoke when ChatGPT shows 6.2 High under Latest and the GPT-5.6 Sol row is missing. The build was tested with a live 6.2 High session. It still reports version 6.2.2. An upstream update can replace the patch.

[Follow the upstream pull request #1051](https://github.com/miuuyy/codex-chatgpt-web/pull/1051) · [Review the TypeScript changes and regression test](https://github.com/miuuyy/codex-chatgpt-web/pull/1051/files)

## Install

Quit any running Codex Web GPT launcher from its tray menu. Keep the original AppImage for rollback. Download the patched AppImage and **SHA256SUMS** from the same release, then run these commands in the download folder.

```sh
sha256sum -c SHA256SUMS &&
chmod +x codex-web-gpt-6.2.2-smoke-fix.1-linux-x64.AppImage &&
./codex-web-gpt-6.2.2-smoke-fix.1-linux-x64.AppImage
```

Sign in inside the launcher. In **Setup**, select **Run smoke test**. The test sends a short prompt and expects `CODEX WEB GPT READY`. After the test passes, **Install models** becomes available.

## What changed

Both bundled copies of `smokeTestExclusive` read the version from the model button and available slider announcements. The test requires one supported version (6.2, 6, or 5.6) and passes it to both selection and the test turn. Missing or conflicting version evidence stops the test when the picker is present. The separate Luna-only path and the original pre-send checks remain in place.

The base is the [upstream v6.2.2 Linux x64 AppImage](https://github.com/miuuyy/codex-chatgpt-web/releases/tag/v6.2.2) with SHA-256 `8b8bd407226908e3722b6da19eae4b542b01d80787d979bf181d11261d917b72`. Only `resources/runtime/app/browser-helper.cjs`, `resources/runtime/app/cli.js`, and `resources/runtime/manifest.json` differ after extraction. The [patch script](https://github.com/Javierg720/codex-chatgpt-web/blob/linux-smoke-fix/apply-smoke-fix.py) operates on the extracted upstream AppImage in a directory named `extracted`. The source archives contain the upstream source and this packaging patch. Use the AppImage to run the tested build.

The upstream proposal also preserves v6.2.2's explicit 5.6 selection on older pickers that show only an effort label and no slider. The downloadable hotfix requires a version in this case. The two versions use the same selection checks on the 6.2 High picker shown below.

## Picker evidence

These two cropped views show the same model picker in a live English session. The active slider announces 6.2 High. The only 5.6 row in the model list is Luna.

![Current 6.2 High slider](docs/smoke-evidence/picker.png) ![Latest selected above 6 and GPT-5.6 Luna](docs/smoke-evidence/rows.png)

## Development checks

The upstream lockfiles are unchanged. Dependency audits flagged Hono in the root project and semver, tar and Vite in the launcher build dependencies. The Vite finding concerns the development server. The packaged AppImage uses the built renderer. See [upstream source](https://github.com/miuuyy/codex-chatgpt-web) for the full project and setup documentation.

## Open Snap desktop apps through Native2 Local

On a Linux desktop with Snap, Python 3 and a systemd user session, run these commands from the cloned repository.

```sh
install -Dm755 scripts/webgpt-open-app ~/.local/bin/webgpt-open-app
~/.local/bin/webgpt-open-app --list
```

Add the [desktop instructions](docs/native2-linux-desktop.md) to your Codex AGENTS.md so WebGPT can use the helper when you ask it to open Firefox or another listed app.
