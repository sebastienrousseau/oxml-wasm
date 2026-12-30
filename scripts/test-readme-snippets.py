#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Run the README's Install and Quick Start as a reader would.

Install: every version it names is the one in Cargo.toml, a `cargo
install` line runs against this checkout, and a `[dependencies]` block
resolves and builds in a new project. The checkout stands in for
crates.io, so the check also holds on a branch whose version is not
published yet.

Quick Start: `$ command` lines run in examples/data and must print what
the README shows; a shell block followed by a `json` block must print
that JSON; Rust runs in the new project; JavaScript runs under Node
against the module wasm-pack built in pkg/ (web target), and each
`expression;  // value` line must have that value.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = tomllib.loads((ROOT / "Cargo.toml").read_text(encoding="utf-8"))["package"]
NAME, VERSION = PACKAGE["name"], PACKAGE["version"]
BLOCK = re.compile(r"^```(\w+)\n(.*?)^```$", re.M | re.S)
JS_RESULT = re.compile(r'^(doc\.\S.*|isWellFormed.*);\s*// (".*"|\[.*\]|\d\S*|true|false)$', re.M)


def section(title):
    """The (language, text) blocks under `## title`."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    body = readme.split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]
    return BLOCK.findall(body)


def run(args, cwd, **extra):
    """Run a command that must succeed; return what it printed."""
    done = subprocess.run(args, cwd=cwd, text=True, capture_output=True, **extra)
    if done.returncode:
        sys.exit(f"{args} failed:\n{done.stdout}{done.stderr}")
    return done.stdout


def expect(what, got, want):
    """Stop when what the README shows is not what happened."""
    if got.strip() != want.strip():
        sys.exit(f"{what}\n  the README shows: {want.strip()}\n  it printed: {got.strip()}")
    print(f"ok  {what}")


def install_binary(blocks, work):
    """Run the `cargo install` line on this checkout; return its bin folder."""
    line = f"cargo install {NAME} --version {VERSION} --locked"
    if not any(line in text for _, text in blocks):
        sys.exit(f"Install does not say: {line}")
    run(["cargo", "install", "--path", ".", "--locked", "--quiet", "--root", work], ROOT)
    print(f"ok  {line} (from this checkout)")
    return Path(work, "bin")


def project(dependencies, code, work):
    """Build, and with `code` run, a new project using the README's block."""
    folder = Path(work, "project")
    (folder / "src").mkdir(parents=True)
    (folder / "Cargo.toml").write_text(
        '[package]\nname = "reader"\nversion = "0.0.0"\nedition = "2024"\n\n'
        f"{dependencies}\n[patch.crates-io]\n{NAME} = {{ path = {json.dumps(str(ROOT))} }}\n[workspace]\n",
        encoding="utf-8",
    )
    uses = "\n".join(re.findall(r"^use .*;$", code, re.M))
    body = re.sub(r"^use .*;$", "", code, flags=re.M)
    (folder / "src" / "main.rs").write_text(f"{uses}\nfn main() {{\n{body}\n}}\n", encoding="utf-8")
    run(["cargo", "run", "--quiet"], folder)
    print("ok  [dependencies] builds in a new project" + (", and the Rust runs" if code else ""))


def console(text, env):
    """Run each `$ command` of a block and compare its output."""
    for part in re.split(r"^\$ ", text, flags=re.M)[1:]:
        command, _, shown = part.partition("\n")
        done = subprocess.run(["bash", "-c", command], cwd=ROOT / "examples" / "data", env=env,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        expect(command, done.stdout, shown)


def shell(blocks, env):
    """Every shell block of Quick Start that says what it prints."""
    for (language, text), (after, shown) in zip(blocks, [*blocks[1:], ("", "")]):
        if language == "bash" and text.startswith("$ "):
            console(text, env)
        elif language == "bash" and after == "json":
            got = run(["bash", "-c", text], ROOT, env=env)
            expect("the shell block", json.dumps(json.loads(got)), json.dumps(json.loads(shown)))


def javascript(code, work):
    """Run Quick Start's JavaScript under Node and check each value."""
    values = JS_RESULT.findall(code)
    built = ROOT / "pkg"
    wasm = json.dumps((built / "oxml_wasm_bg.wasm").as_uri())
    # Node's fetch does not read file: URLs, so the bytes are handed over.
    load = f'(await import("node:fs")).readFileSync(new URL({wasm}))'
    code = code.replace('"oxml-wasm"', json.dumps((built / "oxml_wasm.js").as_uri()))
    code = code.replace("await init();", f"await init({{ module_or_path: {load} }});")
    code += "".join(f"\nconsole.log(JSON.stringify({expression}));" for expression, _ in values)
    script = Path(work, "quick-start.mjs")
    script.write_text(code, encoding="utf-8")
    printed = run(["node", str(script)], ROOT).splitlines()
    for (expression, shown), got in zip(values, printed, strict=True):
        expect(expression, got, json.dumps(json.loads(shown), separators=(",", ":")))


def main():
    """Entry point."""
    install, start = section("Install"), section("Quick Start")
    stated = set(re.findall(r"\b0\.0\.\d+\b", "".join(text for _, text in install)))
    if stated != {VERSION}:
        sys.exit(f"Install names {sorted(stated)}; Cargo.toml says {VERSION}")
    with tempfile.TemporaryDirectory() as work:
        env = dict(os.environ)
        if any("cargo install" in text for _, text in install):
            env["PATH"] = f"{install_binary(install, work)}{os.pathsep}{env['PATH']}"
        rust = "".join(text for language, text in start if language == "rust")
        for language, text in install:
            if language == "toml":
                project(text, rust, work)
        shell(start, env)
        for language, text in start:
            if language == "javascript":
                javascript(text, work)


if __name__ == "__main__":
    main()
