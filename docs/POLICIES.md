<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Policies

## Versioning

oxml-wasm is pre-1.0 and versions move by `0.0.1` per release. Every member
of the oxml family ships the same version number, so a release of one is
a release of all. Any release before 0.1.0 may change the JavaScript or Rust API; the
[CHANGELOG](../CHANGELOG.md) says when one does.

## Minimum supported Rust version

The MSRV is **1.89.0**, declared as `rust-version` in `Cargo.toml` and
built in CI (the MSRV job) and by `scripts/gate.sh`. Development and CI
use the exact toolchain pinned in `rust-toolchain.toml` (1.98.0). The
MSRV moves only with the family's shared floor, in a release whose
CHANGELOG entry says so; oxml documents when and why in its
[MSRV and deprecation policy](https://github.com/sebastienrousseau/oxml/blob/main/docs/MSRV-AND-DEPRECATION.md).

## Dependencies

[DEPENDENCIES.md](DEPENDENCIES.md) lists them. The set only shrinks, and
`scripts/dependency-gate.py` holds it there. A new one of any kind needs
the maintainer's explicit approval, recorded in [`adr/`](adr/index.md).

## Security fixes

Only the most recent `0.0.x` release receives them; see
[SECURITY.md](../SECURITY.md).
