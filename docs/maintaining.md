# Maintaining the kit

- The setup prompt lives in `README.md`, between the lines `<!-- prompt:start -->` and `<!-- prompt:end -->`. It is the only source prompt: the release files (`.txt` and skill) are built from it by `scripts/build.py`. The README stays as short as it can be: what the kit is, three steps and the prompt. Everything else goes in `docs/guide.md`.
- The run prompt is not a file of its own. The setup writes it for each owner: their profile followed by a fixed part. That fixed part lives inside the setup prompt (its step 3), so a change to how the run behaves is made there.
- There is no ready-made run prompt without the setup, on purpose (16 December 2026). An owner can fill in the profile by hand; the README says what they lose.
- Versions are git tags, not file names. To release: add a section to `CHANGELOG.md`, commit, then `git tag vX.Y.Z && git push --tags`. The workflow builds the files and publishes the release.
- `docs/AI-Email-Assistant-Guide.pdf` is the handout of the workshop "Beyond the Owner" (session 2, 17 December 2026): the guide in short, and a copy of the setup prompt as it was in commit c532f93. It is not built by `scripts/build.py`; its source page is kept with Nexion's workshop material. When the prompt changes, print it again from there or say in the next release that the handout is older.
- Test a change on a demo mailbox before releasing, and record the result in `docs/tested-on.md`.
