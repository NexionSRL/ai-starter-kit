# Maintaining the kit

- `prompts/email-setup.md` is the only source prompt. The release files (`.txt` and skill) are built from it by `scripts/build.py`.
- The run prompt is not a file of its own. The setup writes it for each owner: their profile followed by a fixed part. That fixed part lives inside `prompts/email-setup.md`, so a change to how the run behaves is made there.
- There is no ready-made run prompt without the setup, on purpose (16 December 2026). An owner can fill in the profile by hand; the README says what they lose.
- Versions are git tags, not file names. To release: add a section to `CHANGELOG.md`, commit, then `git tag vX.Y.Z && git push --tags`. The workflow builds the files and publishes the release.
- Test a change on a demo mailbox before releasing, and record the result in `docs/tested-on.md`.
