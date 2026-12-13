# Developing Boards Anki for ChatGPT

Claude and ChatGPT have separate maintainers, sources and release schedules. This directory contains only the free Step 1 Preclinical Lite and Step 2 CK Lite packages. Keep routine ChatGPT work here. Get explicit approval before changing Claude files, shared root files or repository configuration.

## Preserve each package

- Keep both packages independently installable from their own ZIPs. Preserve package IDs, folder names, versions, local marketplaces, hidden files, setup assets and command names unless the requested change requires an approved update.
- Keep the README for students and `BOARDS-ANKI-INIT.md` for Codex. Preserve compatible package discovery, the local Step Study project, separate exam folders, AnkiConnect, read-only export, search, table rendering and `/updateanki`.
- Preserve medical guidance, templates and output formats unless a substantive change is requested. Keep Pro optional and separate. Review upstream changes individually. Never automatically synchronize Claude skills or introduce a shared build.
- Keep the toolkit templates under the setup skills. Install test toolkits in disposable projects outside the repository. Never run an export into a package or edit a student's Anki collection.

## Develop on a branch

1. Check for existing changes. Fetch `origin`, confirm `origin/dev` and create a fresh development branch from it. Never commit directly to `dev` or `main`. Never force-push or rewrite shared history.
2. Test the affected packages and review the whole change, including staged, untracked and ignored files. Get approval to commit and separate authorization to push and open a pull request targeting `dev`. Request Vivian's review.
3. Coordinate the move to `main` through Vivian's release process. Obtain explicit authorization before merging, tagging or publishing. Never use or change `step1-preclinical-v*` or `step2-ck-v*` tags.

## Test and distribute

- Validate manifests, frontmatter, paths, launcher permissions and commands. Use a temporary home and `CODEX_HOME` to test each extracted package alone and both together. Check installation, reinstall, exam selection, export, search, table output, repeat refreshes and failure handling with synthetic data.
- Record automated results separately from live desktop, AnkiConnect, remote marketplace and Claude tests. Report failures and untested behavior. Check that Claude discovery and packaging remain unchanged.
- Never commit or package personal Anki files, exports, settings, matches, review data, credentials, restricted questions, lecture material, Pro code or installers. Review content as well as filenames, including hidden files and the default toolkit configs.
- Build each ZIP from reviewed files in its own folder at the approved `main` commit. Include `.agents/plugins/marketplace.json`, the manifest, guides, skills, scripts, icons and license notices. Inspect all members, extract into a clean folder and verify checksums. Keep build output and internal reports out of Git and release packages.
- Version each ChatGPT edition independently. Record the credited Claude source version for each release or mark it unverified. Preserve Vivian's attribution and the [split license](../LICENSE). Publish both ZIPs together in one release, tagged `chatgpt-lite-<YYYY-MM-DD>`, titled "ChatGPT: Step 1 + Step 2 Lite (free) — <Month Year>", with each ZIP named exactly like its folder. Never mark a ChatGPT release Latest: the README's Claude download buttons depend on the Latest release.
