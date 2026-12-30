# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- CI checks that two builds give the same bytes, that no API break goes
  unannounced, that the README's install and Quick Start run, that links
  resolve, and that the development container builds and opens in under a
  minute. `scripts/gate.sh` runs all but the container.
- `scripts/dependency-gate.py`: the set of third-party crates, actions,
  images and tools can only shrink.

### Changed

- **The documentation moved from `doc/` to `docs/`.** A link to a file
  under `doc/` on GitHub needs the new path.
- Updated `wasm-bindgen-test` 0.3.80; `taiki-e/install-action` 2.91.10 and
  `github/codeql-action` 4.39.7.
- The README's images are served from cloudcdn.pro.
- `dtolnay/rust-toolchain` moved to `d915a31`.

## [0.0.22] - 2026-12-09

### Changed

- Depends on the published oxml 0.0.22 (`=0.0.22`), the family's
  release this crate ships with. oxml 0.0.22 fixes GHSA-jxm2-mmgm-ggm5:
  the streaming reader held memory in proportion to the number of
  distinct names in a document.

### Fixed

- **Lockfiles moved off the yanked serde 1.0.229** (and its `serde_core`
  and `serde_derive`) to 1.0.230, which `cargo deny` required.

## [0.0.21] - 2026-12-08

### Added

- **Repository files for contributors and verifiers:** `AGENTS.md`,
  `SUPPORT.md`, `DEVELOPMENT.md`, `.editorconfig`, a local-only
  pre-commit config, a dev container, `KEYS.asc` with the signing keys'
  fingerprints, and `doc/VERIFYING.md`, whose tag, checksum and
  provenance steps were run against v0.0.20. `SECURITY.md` states the
  support period.
- **REUSE-style licensing:** `LICENSES/` holds both licence texts,
  every Rust, Python and shell file carries an SPDX header, and
  `scripts/check-spdx.py` enforces both in the gate and CI.

### Changed

- Depends on the published oxml 0.0.21 (`=0.0.21`), the family's
  release this crate ships with. oxml 0.0.21 fixes GHSA-ccjf-58vf-f66c
  (CVE pending): denial of service through `<!ATTLIST>` defaults,
  quadratic entity expansion and deep serialisation.
- The ClusterFuzzLite base image moves to its current digest.
- `.github/allowed_signers` trusts the CachyOS workstation's ED25519
  key (`SHA256:6ikFVl77+EMgfPWWJIlHX5RFh3JMONgPABu/dT6nir8`), and every
  entry names the GitHub noreply address. Earlier tags still verify.
- `serde_json`, reached only through the `wasm-bindgen-test`
  dev-dependency, moves from 1.0.151 to 1.0.157 in `Cargo.lock`,
  clearing RUSTSEC-2026-0649, RUSTSEC-2026-0650 and RUSTSEC-2026-0659.

## [0.0.20] - 2026-12-05

### Added

- **Fuzzing on every pull request.** ClusterFuzzLite builds the fuzz
  targets from `.clusterfuzzlite/` and fuzzes the code a pull request
  changes for five minutes, starting from the tracked seeds.
- **The gate replays the fuzz seeds.** `make fuzz-replay`, also a step
  of `scripts/gate.sh`, runs every tracked seed through its target on
  the stable toolchain, without cargo-fuzz, so an input that once
  found a bug stays checked.

### Changed

- Depends on the published oxml 0.0.20 (`=0.0.20`), the family's
  release this crate ships with.
- The ClusterFuzzLite base image moves to its current digest.

## [0.0.19] - 2026-12-03

### Changed

- **No personal email address.** Security and conduct reports go
  through GitHub's private vulnerability reporting, and the Cargo
  `authors` field and SPDX headers name the GitHub noreply address.
  `.github/allowed_signers` keeps the original key's principal, so the
  0.0.17 tags still verify.
- **Provenance on the release page.** Each GitHub release attaches the
  build's SLSA attestation as `oxml-wasm-<version>.sigstore.json` (check it
  with `gh attestation verify <file> --bundle`) and its in-toto envelope
  as `oxml-wasm-<version>.intoto.jsonl`. The Checksums block lists every
  attached asset; it used to leave out the `.sha256` file.
- **Scorecard can read branch protection.** The Scorecard analysis uses
  a read-only `SCORECARD_TOKEN` when the secret is set, so the
  Branch-Protection check no longer ends in an internal error.
- **CI on the latest actions and tools.** Every pinned action and
  CI-installed tool moves to its latest release (codeql-action 4.39.5,
  install-action 2.90.12, cargo-deny-action 2.1.5, cargo-audit 0.23.0,
  cargo-llvm-cov 0.9.2 and others), the same in every family repository.
- **Built on the family's 0.0.19.** The `oxml` pin moves
  from `=0.0.18` to `=0.0.19`, published on crates.io, so every
  member of the suite ships the same version.

## [0.0.18] - 2026-12-02

### Added

- **Markdown lint.** markdownlint-cli2 runs in CI (`markdown` job), in
  `scripts/gate.sh` and as `make markdown`, with the rule exceptions
  and their reasons in `.markdownlint-cli2.jsonc` (ADR 0001).
- **Decision records** in `doc/adr/`, starting with the Markdown lint
  dependency and Scorecard publication. `CONTRIBUTING.md` states that a
  new dependency needs the maintainer's approval, recorded there.

### Changed

- **Release tags may be signed with the maintainer's Secretive key.**
  `.github/allowed_signers` lists it beside the original ED25519 key,
  and the trust test proves an ECDSA signer verifies.
- **The OpenSSF Scorecard score is published.** The workflow uses
  `ossf/scorecard-action` pinned by commit SHA in a job that passes the
  publishing service's checks; the README shows the template's score
  badge (ADR 0002).
- **The README links the family manual** at
  <https://oxmllib.com/wasm/>.

- **Built on the family's 0.0.18.** The `oxml` pin moves
  from `=0.0.17` to `=0.0.18`, published on crates.io, so every
  member of the suite ships the same version.

### Fixed

- The lockfile resolved the yanked `pin-project-lite` 0.2.17, a
  development-only dependency; it now resolves 0.2.19.
- `doc/ARCHITECTURE.md` had an unlabelled code fence, and
  `doc/TESTING.md` a trailing blank line.
- The publish dry-run fixture in `scripts/test-publish-dry-run.py`
  still named version 0.0.13; it now names the crate's version.

## [0.0.17] - 2026-12-02

### Changed

- **Family re-sync at 0.0.17.** The oxml suite had drifted between
  0.0.13 and 0.0.16; every member now ships 0.0.17, so this crate
  moves from 0.0.13 straight to 0.0.17 (0.0.14 to 0.0.16 were never
  released). Package and fuzz harness metadata are aligned.
- **Upgrade to `oxml` 0.0.17** (`=0.0.17`), the family release this
  crate ships with, in `Cargo.toml`, `Cargo.lock` and `fuzz/Cargo.lock`.
  The branch first moved from 0.0.12 to 0.0.13 (Dependabot #79).
- **CI action updates.** `github/codeql-action` group,
  `EmbarkStudios/cargo-deny-action` 2.1.4 and `taiki-e/install-action`
  2.90.10.
- **README follows the portfolio template**, checked in CI by
  `scripts/check-readme.py`. Issue and pull request templates and
  `CODEOWNERS` added.
- **Complexity ratchet.** Every function in `src/` is held to
  cyclomatic 10, cognitive 15, Halstead difficulty 30 and 60 lines in
  CI, against `complexity-baseline.tsv` (no existing offenders).

### Fixed

- **The README's install instruction.** It said
  `npm install oxml-wasm@0.0.13`, but the package is not on npm; it is
  built with `wasm-pack` and installed from `./pkg`.
- **`fuzz/Cargo.lock` still resolved oxml 0.0.12**, so the fuzz
  workspace failed to build with `--locked`.
- **Action-pin tests compared one hardcoded SHA**, so every Dependabot
  action update failed them; they now check the pin's shape.

## [0.0.13] - 2026-10-31

### Security

- **Dual-lockfile security auditing.** Enforce `cargo audit --deny warnings`
  across both `Cargo.lock` and `fuzz/Cargo.lock` in
  `.github/workflows/security.yml`.

### Changed

- **Ecosystem release cycle v0.0.13.** Align package and fuzz harness
  metadata at `0.0.13` across the `oxml` suite.

## [0.0.12] - 2026-10-31

### Changed

- **Upgrade to `oxml` 0.0.12.** Align package and fuzz harness metadata
  at `0.0.12` and refresh root and fuzz lockfiles.
- **Automated GitHub release pipeline.** Add the `release-page` workflow
  job to verify the published crates.io archive, generate CycloneDX SBOMs
  and SHA-256 checksums, and attach SLSA build provenance attestations.
- **Scorecard pull-request SARIF parity.** Normalize `pull_request`
  Scorecard SARIF output so `supply-chain/branch-protection` and
  `supply-chain/online-scm` configurations are always reported.
- **CI and release action updates.** Advance `Swatinem/rust-cache` to
  v2.9.3, `taiki-e/install-action` to v2.88.0, `github/codeql-action` to
  v4.39.1, and `rust-lang/crates-io-auth-action` to v1.0.6.

## [0.0.11] - 2026-10-17

### Changed

- Pin Scorecard execution by verified container digest and disable public
  results publication. Retain SARIF artifacts, categorize posture findings
  in GitHub code scanning, and display workflow status instead of a score.

- Permit NCSA only for libfuzzer-sys 0.4.13 in the fuzz workspace;
  retain the root license policy and check both graphs in CI.
- Require an annotated tag signed by the approved public key, with the
  exact project/version subject, and use crates.io Trusted Publishing
  instead of a stored publishing token. Registry configuration still
  requires independent confirmation before tagging.

- Characterize scalar and direct-text conversion for comments, processing
  instructions, text and namespace nodes. Native branch coverage passes
  the unchanged 80% floor on the pinned nightly toolchain.
- Align unpublished harnesses at 0.0.11 and match example coverage to
  exact source paths, with negative regression contracts in local/CI gates.
- Wait for all actual release prerequisites before compiling, propagate
  publication failures and keep the laptop helper dry-run-only.

- Apply explicit untrusted-document resource limits at the application
  boundary; query frontends also use per-call XPath evaluation budgets.

- Align the publishable package and family dependencies at 0.0.11,
  refresh root/fuzz lockfiles, and retain Rust 1.89.0 as the minimum.
- Validate closed issue/dependency changes against current sources and
  use pinned compiler, coverage, fuzz and audit tools in CI.

- **Breaking: the MSRV is now Rust 1.89.0** (was 1.86.0), one floor
  shared with the maintainer's other Rust crates.
- **The MSRV job checks its toolchain first.** It already set
  `RUSTUP_TOOLCHAIN`; it now also asserts `rustc --version` before
  building.

## [0.0.10] - 2026-10-05

### Changed

- **Upgrade to `oxml` 0.0.10.** XPath predicates apply per context node
  (`//row/cell[1]` returns one cell per row), `(//a)[1]` parses, and
  node-set comparisons are existential, as XPath 1.0 specifies.
- **XPath expressions are budgeted.** Every query compiles with
  `Limits::strict()` (1,000 operators, 32 nesting levels); a deeper
  expression is an error rather than a stack overflow.
- **Ecosystem release cycle v0.0.10.** Begin next iteration cycle across the
  entire lockstep suite.
- **Documentation migration.** Migrated website and rendered manual to
  `oxmllib.com/wasm` (`oxmllib.github.io`) using the Lucid SSG theme.

## [0.0.9] - 2026-10-04

### Changed

- **Upgrade to `oxml` 0.0.9.** Accelerated in-browser XML parsing via
  chunked SWAR scanning and generational arena slot recycling.

## [0.0.8] - 2026-08-29

### Added

- A fuzz target over the exported operations, run for 300 seconds on
  every pull request.

- **The examples are measured against the public API** of `core`,
  where the deciding logic lives. The `#[wasm_bindgen]` layer is
  excluded per-function -- it needs a JavaScript runtime and is
  covered by the Node examples -- so a plain `pub fn` added beside it
  is still checked.

### Security

- **`wasm-pack` is installed through a pinned action** rather than
  `curl -sSf https://... | sh`. The script was fetched over the
  network and executed unverified on every run, so whatever it
  contained that day became part of the build.

- **`cargo audit` and `cargo deny` now actually run.** The badge said
  they did; only `oxml` had the workflow.

- Every action pinned by commit SHA, branch coverage gated, CodeQL
  added, and the DCO enforced.

## [0.0.7] - 2026-08-28

### Added

- **Benchmarks** for the exported operations, measuring `src/core.rs`
  natively rather than through WebAssembly. That isolates the parsing
  and query work from the JavaScript boundary, so a change in one is
  not read as a change in the other -- and it is why the figures say
  what they cannot tell you.

- A **gate script** (`./scripts/gate.sh`) running everything CI runs,
  including the `wasm-pack` steps. It skips those *loudly* when the
  tool is absent, counting that as a failure: a check that vanishes
  with its tool reports success over what it did not run.

- The Node examples now **run in CI**. `basic.mjs` opens by saying "an
  example that asserts fails CI instead" and the README listed them as
  "Runnable, and run in CI". Nothing ran them.

### Changed

- Built on oxml 0.0.7, which reads a document from any `BufRead`. The
  suite ships one version number across all six crates.

- `core` is public, so the benchmark can reach it.

- The README now follows the same shape as the rest of the suite, and
  gained the Benchmarks, Documentation and Acknowledgements sections
  it lacked.

## [0.0.6] - 2026-08-26

### Changed

- Built on oxml 0.0.6 and xmlschema 0.0.6. The suite ships one version
  number across all six crates.

  xmlschema 0.0.6 is the substantial half of this release: its W3C
  conformance pass rate moved from 71.7% to 95.6%, and its coverage of
  the suite -- the share of tests that produce an answer meaning
  anything -- from 27.0% to 87.6%. Schemas this crate previously read
  as valid, and did not enforce, are now either enforced or reported
  as unenforceable.

## [0.0.5] - 2026-08-24

### Changed

- Built on oxml 0.0.5, which completes `XPath` 1.0: all thirteen axes
  and all 27 functions.

  **One behaviour change reaches expressions passed through this
  crate.** A function name outside the specification's library, or a
  call with the wrong number of arguments, used to compile and evaluate
  to an empty node-set. Both are now compile errors, reported with an
  offset. `starts-with("abc")` answered `true` before, because the
  absent argument read as the empty string.

  Six functions that previously answered `""` now work:
  `substring-before`, `substring-after`, `translate`, `name`, `id` and
  `lang`. So do the `following`, `preceding` and `namespace` axes.

## [0.0.4] - 2026-08-24

### Added

- An optional array of `"PREFIX=URI"` bindings on `queryText`,
  `queryValue` and `queryCount`. oxml 0.0.4 resolves prefixes in
  `XPath` name tests instead of matching on the local part alone.

## [0.0.3] - 2026-08-22

### Added

- Initial release. WebAssembly bindings for oxml: XML parsing and XPath in the browser
- Tracks the version line of the [`oxml`](https://github.com/sebastienrousseau/oxml)
  core, so a given version of any suite member is built and tested against
  the matching core.

[0.0.3]: https://github.com/sebastienrousseau/oxml-wasm/releases/tag/v0.0.3
