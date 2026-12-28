# Manual browser-upload plan

This is a plan for the repository owner, not authorization for an assistant to publish. No GitHub repository, remote or upload was created during preparation. Choose the correct signed-in GitHub account yourself; its identity was not determined from local configuration. Local Git identity and credentials are unchanged.

## Audited upload material

The exact public set is in [public file manifest](../publication/public-file-manifest.json), with findings in [publication audit](PUBLICATION_AUDIT.md). The local-only `.publication-local/batches/` directory contains three upload batches, copied byte-for-byte from that set, with repository-relative folder structure preserved:

| Local batch | Files | Contents |
|---|---:|---|
| `01-core` | 55 | Root documents, skills, references, integrations, tests, publication audit/plan/manifest, upstream inventory/tree and third-party license |
| `02-upstream-other` | 59 | Inert upstream snapshots other than skills/tests, including source LICENSE and the placeholder environment example |
| `03-upstream-skills-tests` | 77 | Inert upstream skill and test-source snapshots |

These directories themselves are not public repository paths. Upload their **contents**, preserving relative paths, not the outer `01-core`/`02-...`/`03-...` folder names. No `.git` metadata or study copy belongs in an upload.

GitHub currently permits up to 100 files per browser upload and 25 MiB per file. Each batch is below 100 files and every file is below 25 MiB. These limits and upload steps were checked against [GitHub's file-upload documentation](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository). This plan uses three web commits, not a single local initial commit. Do not assume successive upload pages can combine all files into one commit. GitHub does not unpack an uploaded ZIP into a source tree.

## Steps for the owner when ready

1. Review the manifest and audit findings. If anything has changed, stop for a fresh audit and regenerate the local batches. Review the signed-in GitHub username/Owner and commit-email privacy settings; a browser account was not verified here.
2. Create an empty repository named, for example, `linkedin-creator-workbench`. Choose the intended owner. Do not auto-generate README, LICENSE or .gitignore, because audited versions are supplied. To finish assembly before exposing a partial tree, you may start private, verify all batches, then deliberately change visibility to public. Creation and visibility changes are publication actions for you to perform, not actions already taken. See [GitHub's repository-creation guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).
3. In Finder, open the workbench and press Command-Shift-period to show hidden items. Open `.publication-local/batches/01-core`. In the empty repository's upload screen, drag **all contents** of this batch. Include `.gitignore`. Confirm root paths are `README.md`, `skills/...`, `third_party/...`, etc., with no `01-core` prefix. Commit with a message such as `Add ICT creator workbench skills and integration source`.
4. At the repository root, use **Add file → Upload files** for the contents of `02-upstream-other`, then commit. Upload the `third_party` subtree at root; do not flatten paths or browse into `third_party` and accidentally nest it twice. Include hidden snapshot folders such as `.agents`, `.claude-plugin`, `.codex-plugin`, `.github` and the `.env.example.txt` dummy source file. They live under `third_party/upstream-source`; they are not active root plugins/workflows.
5. Repeat at root with the contents of `03-upstream-skills-tests`. Existing folders are supplemented by the new file paths; do not replace or remove earlier files. Keep upstream attribution and license files in place.
6. Before making a privately assembled repository public, inspect the final tree and counts against the 191-path manifest. Check README rendering, twelve `skills/*/SKILL.md` files, root and upstream/integration licenses, all 136 snapshots, and nested dotfiles. No path should begin with a batch name, `.publication-local` or `.git/`; there must be no RTF study, real .env, author memory, private analytics or credentials. If GitHub blocks anything as a secret, stop and investigate; do not bypass protection merely because this local scan passed.
7. Only after that review, complete any intended public-visibility change yourself. Do not enable integrations or run source/test commands as part of uploading.

Browser upload does not honor `.gitignore` as an exclusion filter and does not verify this manifest automatically. That is why the bounded local batches contain only the intended files. Recheck their contents before choosing them. Browser commit authorship follows GitHub settings, not this machine's absent Git user configuration. If you require exactly one initial commit instead of the three-commit browser route, pause for a separately authorized Git-based workflow and chosen identity; this preparation did not configure one.
