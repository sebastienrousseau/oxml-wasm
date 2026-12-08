#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Build the Node package and run every Node example.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

wasm-pack build --target nodejs --quiet
for script in examples/node/*.mjs; do
  echo "=== $script ==="
  node "$script"
done
