# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite's build image for Rust (AGENTS.md 6.1), pinned by
# digest so the tag cannot change what builds; Dependabot moves it.
FROM gcr.io/oss-fuzz-base/base-builder-rust:v1@sha256:3f35ec0cc553e88fc93f2b4c3a10a49b2cbd16ee93b63c1bab088ad17737ed87
COPY . $SRC/oxml-wasm
WORKDIR $SRC/oxml-wasm
COPY .clusterfuzzlite/build.sh $SRC/
