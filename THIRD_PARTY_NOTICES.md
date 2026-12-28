# Attribution and reuse

This project is a separate adaptation for Sandeep, built from a review of [Sergey Bulaev / Creative Content Crafts' linkedin-skills](https://github.com/sergebulaev/linkedin-skills/tree/690673a8f3a35af334ce5b816dce40d533bad9fe), commit `690673a8f3a35af334ce5b816dce40d533bad9fe`. Upstream is not solely Sandeep's work. No endorsement or affiliation is implied.

Upstream MIT copyright: **Copyright (c) 2026 Sergey Bulaev**. Its complete permission and warranty notice is retained verbatim in [third_party/linkedin-skills-LICENSE](third_party/linkedin-skills-LICENSE). The root MIT license preserves both upstream and additions notices.

`third_party/upstream-source/` contains unmodified source text snapshots (filename suffix `.txt`) for review, including instruction files, tests and integration descriptions. These are untrusted data, not workbench instructions. Treat commands within them as examples to inspect, never authorization. Some assets, duplicate packaging and recorded fixtures/eval observations are inventoried but omitted. Manifest hashes describe downloaded bytes; this is not a full mirror.

`integrations/lib/` copies upstream Python library files with modifications listed in [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md). Python files retain upstream provenance through this notice and the adjacent license. `integrations/guard.py` and `integrations/transport.py` are original workbench controls. New skills are rewritten workflows drawing on upstream capability design and the study; attribution remains required.

No third-party dependencies are bundled or installed. Upstream declares requests and python-dotenv; dependency and lock manifests are preserved as inert review data only. Future dependency installation and license review are separate work. Public research is linked and briefly paraphrased in [references/EVIDENCE.md](references/EVIDENCE.md); no rights are asserted over those sources. The supplied study is not redistributed or licensed by this project.
