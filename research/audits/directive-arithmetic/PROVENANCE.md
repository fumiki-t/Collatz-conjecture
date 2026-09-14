# Directive input provenance

Input `collatz_directive_arithmetic_20260912_bundle.zip`, 18 members.
ZIP SHA-256: `09585faa8140ad56cab4439e4e33573b3641c2d7fee5518b752914263377b5a5`.
All 17 member hashes checked before acceptance-bound computation:

```text
81f5e3256d01a49435aadf83c9c69908be076b367207eaeee8b01d2fccb60485  CODEX_PROMPT_JA.md
41e409da918492f9674a7be1cb7e05d2355e6a97a1f8a3ca3ee892d5d3068597  PROOF_JA.md
33c598f86f664cf96074d3c4732ef8c63eed20d5f463ba0310f088c9be5ed1ed  PROVENANCE.json
910ad636a0a2d3798aac108ed8fe13550588048ddd6b4c4937357d15b0cfd680  README.md
e5e64843dbcc6e6dc68114f9d6d4c53680e8fdc99420b950ecd98ace85f77820  RESEARCH_LOG_JA.md
f4deb2448230f0df97e440bc8d7b42e4ece018ce501d0a65c9f3714ab8910834  RUN_RECORD.md
871cc74058ea71c99c76f8fb2c6b3037dbe307dae60c923bc92d38f0d292f4bb  build.log
2359ba6bded964ebe4a8c0316199bcd7b182deff6163b9a636814d75cb6028d2  build.py
871cc74058ea71c99c76f8fb2c6b3037dbe307dae60c923bc92d38f0d292f4bb  build_rerun.log
24160acf876041baa79e9a7280b5abc227c29c3a907db31676df50ba2fa01240  evidence.json
16834eba6c3510275e5a87b129be9aabcf60f7d78b186b1eb62430173f69a602  test_checks.py
1b44e3c9dd74d2c13b8f5520adff4792ec622b8e4a7422876677e959b324b2d4  tests.log
43668a223572418f5789a78821bbd6404d522e5b52d9b42d0bf9fae005516ee5  tests_optimized.log
d08f00dc021b889fe7fac7760d829b5c44a6a2bbd3939e362c1c18c08ddca0f8  verification.json
fdc4589f950faad35c5d4f1c7014773cc7b9603173f793495fb62dd63538ebff  verify.log
efda1fd0fa3728f909cda0ce5775f4a0666d4135f36947406cefefde7f10b1d6  verify.py
fdc4589f950faad35c5d4f1c7014773cc7b9603173f793495fb62dd63538ebff  verify_optimized.log
```

PROPOSAL.md and REQUEST.md are byte-identical to the supplied proof and
prompt. The proposal remains a provenance document; REPORT.md defines the
audited scope. Supplied auxiliary, certificate, composition and constant
values regenerate exactly; only top-level evidence format/status changes
to the bounded VERIFIED_FINITE schema. Supplied logs do not establish local
execution. The earlier unbundled repeat-survivor exploration is not accepted.

Code was adapted, not independently authored. Added checks exercise shifted
Q_s through s=10, actual normalized recurrence propagation through the
4096-coefficient window, signed common-denominator rational separation,
mandatory families and typed constant rejection. Independent verification
means logical reconstruction, not a different author or machine-formal proof.
The audit additionally found NG52's directive-uniform finite-match obstruction;
its all-k derivation and seven finite delayed-split checks are new local work,
not supplied evidence.
No unrelated workflow/publication bundle was included; old scratch and
accepted artifacts remain unchanged.
