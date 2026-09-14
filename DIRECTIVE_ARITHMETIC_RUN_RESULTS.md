# Directive arithmetic — run and audit record

`proves_collatz=false`. Baseline: `158a0cbc3ec424138b706725915712349ad1d8ee`.
Branch: `codex/directive-arithmetic`. See the [proof audit](research/audits/directive-arithmetic/REPORT.md),
[proposal](research/audits/directive-arithmetic/PROPOSAL.md),
[provenance](research/audits/directive-arithmetic/PROVENANCE.md) and
[experiment contract](research/experiments/directive-arithmetic.json).

## Accepted scope

P287 records finite flatness with leading Q_s (including s=10) and signed
rational parity separation. P288 excludes nonperiodic binary uniform
hierarchies with abs(D_k)/R_k->0; bounded lengths imply that condition.
The A5/B5/C8 safe hierarchical class is a corollary, also obtainable from
the simpler low-density repeat argument. This is not general Collatz orbit
coverage, forward block concatenation, or a uniform finite-match rate over
directives. P285/P286 and all prior statuses/artifacts remain unchanged.

## Finite results (E67)

| Check | Count |
|---|---:|
| Auxiliary pairs | 5 |
| Source-range queries | 20 |
| Distinct (schedule family,prefix length) replays | 10 |
| Complete A5/B5/C8 schedules through depth 4 | 121 |
| Finite functional-equation rational-point evaluations | 2667 |
| Supplied small-degree flatness diagnostics | 1206 |
| Added degree-ten, 4096-coefficient shifted-Q cases | 80 |
| Mandatory-family/periodic/empty words | 65 |
| NG52 delayed-split counterfamily cases | 7 |
| Signed rational source presentations | 315 |
| Rational height inequalities | 7875 |
| Distinct-state / equal-state pairs | 62112 / 32388 |

Each of five schedule families excludes every `1<=S<=2^B` for
B=8,32,128,512 with its certified prefix. Prefix lengths range from 161
to 51201. Some first nonzero degrees are 32, not 21; each certificate uses
its actual degree, valuation and accumulated loss. The supplied five
auxiliaries, twenty certificates, 121 compositions and constants match the
regenerated data exactly. Duplicate queries are not distinct words; the
315 presentations are not claimed to be distinct reduced rationals.
No full 2^21 auxiliary catalog was computed. NG52 additionally proves that
a directive-wide finite-match bound is false, even with lengths <=5:
sigma^k(A5-tail), sigma=(010,101), matches source 1 for exactly 3^k bits.
The seven checks corroborate the all-k proof; the family does not belong
to the permanent-safe subclass for k>=1.

Generator: optional SymPy fraction-free nullspace, substitution expansion,
affine modular inverse and population recurrence. Standalone verifier:
standard-library sparse rational polynomials, mixed-radix bit reconstruction,
carry lifting and direct composite images. It imports no generator or
computer algebra, and acceptance works under `-I -S -O`. Separate source
files do not establish independent authorship; this is audited supplied
code with logically different reconstructions. The universal proof is
written mathematics, not inferred from finite output or proof-assistant
formalization.

## Reproduction

From repository root (Python 3.13.0 used locally):

```sh
.venv/bin/python -m pip install -r research/audits/substitution-arithmetic/requirements-generator.txt
.venv/bin/python -m src.directive_arithmetic_search --artifact-dir artifacts
.venv/bin/python -I -S -O verifier/verify_directive_arithmetic.py --artifact-dir artifacts --output artifacts/directive_arithmetic_verifier.json
.venv/bin/python -m pytest -q tests/test_directive_arithmetic.py
.venv/bin/python scripts/build_claim_index.py --check
.venv/bin/python scripts/research_health.py --strict
```

For isolated regeneration use a fresh directory as both artifact-dir values
and for the verifier output. Optional SymPy 1.14.0/mpmath 1.3.0 are already
pinned by the preceding supplement; the verifier needs neither. Strict
health must run from a clean worktree. Do not rewrite old artifacts.

## Corrections and acceptance

The first local pytest adaptation exposed a supplied module-global dynamic
test function and misplaced added unittest methods as pytest fixtures.
They were moved into the proper test class / removed from module discovery;
no arithmetic result or old test was dropped. Tests explicitly reject
bool/float constants, common y factors, mutated source digests, changed
composition/certificate data, oversized levels and flatness-premise failures.

Tested implementation commit: `4b64605c6bf5c20009187297f0c9479219d8c4f1`.
Focused tests: **58 passed** (46.41s); optimized unittest subset: **35 passed**
(40.168s). The selected dependency suite in a clean detached worktree:
**646 passed** (96.14s). These overlapping counts are not additive.
Strict research health passed with no errors or warnings: 386 claims,
320 artifacts; all 183 tracked Markdown documents passed link checks.
The exact selected-suite command and further details are in the experiment's
`recorded_result`. The worktree remained clean after validation.
The 320-entry `artifacts/SHA256SUMS` manifest has SHA-256
`d16adb7b6dbee431d47e4ee958eb4edb7340c40c73db6a2b814fece9cd45d05e`.
All three new artifacts are byte-identical on isolated regeneration;
the 317 earlier artifact hashes are unchanged.
No full repository suite or wholesale historical proof re-audit is claimed.
No workflow or publication system was added.

## What this result does not prove

It does not prove a hierarchy for every positive ordinary orbit, exclude
positive nontrivial cycles or all safe words, or establish a directive-wide
finite-match constant. Larger alphabets, nonuniform substitutions and
unbounded nonmixing lengths remain outside the theorem. The next missing
bridge is ordinary source/carry/lift arithmetic forcing such a structure
or another high-valuation/low-height contradiction. H112/H72/H89/H133 and
EXT08 remain OPEN; P119 stays CONDITIONAL; Collatz is not claimed proved.
