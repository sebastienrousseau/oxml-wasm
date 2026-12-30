<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/oxml/v1/logos/oxml.svg" alt="oxml-wasm logo" width="128" />
</p>

<h1 align="center">oxml-wasm</h1>

<p align="center">
  XML parsing and XPath 1.0 in the browser and in Node: WebAssembly bindings for
  <a href="https://github.com/sebastienrousseau/oxml">oxml</a>, with no C
  toolchain and zero <code>unsafe</code> code.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/oxml-wasm/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/oxml-wasm/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://crates.io/crates/oxml-wasm"><img src="https://img.shields.io/crates/v/oxml-wasm.svg?style=for-the-badge&color=fc8d62&logo=rust" alt="Registry" height="28" /></a>
  <a href="https://docs.rs/oxml-wasm"><img src="https://img.shields.io/badge/docs.rs-oxml--wasm-66c2a5?style=for-the-badge&labelColor=555555&logo=docs.rs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/oxml-wasm"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/oxml-wasm?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/14314"><img src="https://img.shields.io/cii/level/14314?style=for-the-badge&label=OpenSSF%20Best%20Practices&logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/rust-1.89.0%2B-93450a.svg?style=for-the-badge&logo=rust" alt="Rust 1.89.0 or later" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/oxml-wasm/v1/images/demo-0.0.22.gif" alt="cargo running the query_a_document example: oxml-wasm parsing a document and answering XPath queries" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): build with `wasm-pack`, or depend on the crate
- [Requirements](#requirements): toolchain floor, runtimes
- [Quick Start](#quick-start): parse and query in ten lines

**The oxml-wasm ecosystem**

- [The oxml-wasm ecosystem](#the-oxml-wasm-ecosystem): oxml, xmlschema, oxml-cli, oxml-wasm, oxml-mcp, oxml-lsp, oxml-json

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): `DOMParser`, `fast-xml-parser`, `libxmljs`, and migrating from `DOMParser`
- [Benchmarks](#benchmarks): the core operations, measured natively; bundle size
- [Features](#features): every exported method, memory, errors
- [Configuration](#configuration): build targets and fixed limits
- [Examples](#examples): Node and the browser

**Operational**

- [When not to use oxml-wasm](#when-not-to-use-oxml-wasm): limitations
- [Development](#development): the gate, fuzzing, CI
- [Security](#security): guarantees and compliance
- [Documentation](#documentation): all reference docs, and the FAQ
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

---

## Install

### As a JavaScript package, built from source

`oxml-wasm` is not published to npm. Build the package with
`wasm-pack` and install it from the directory that produces:

```bash
wasm-pack build --target web      # for a browser
wasm-pack build --target nodejs   # for Node
wasm-pack build --target bundler  # for webpack, Vite, Rollup
npm install ./pkg                 # the generated package is named oxml-wasm
```

### As a Rust crate

```toml
[dependencies]
oxml-wasm = "=0.0.22"
```

The crate is on [crates.io](https://crates.io/crates/oxml-wasm), for a
Rust project that builds its own WebAssembly module on top of it.

[Repology](https://repology.org/project/rust:oxml-wasm/versions) tracks which
distributions ship oxml-wasm.

---

## Requirements

| | Floor | How it is held |
| :--- | :--- | :--- |
| Rust (to build from source) | 1.89.0 (`rust-version` in `Cargo.toml`) | `./scripts/gate.sh` runs an MSRV build; CI and the gate build with the pinned 1.98.0 |
| Build tool | `wasm-pack` 0.15.1 | the version CI installs |
| Browser | any with WebAssembly | there is no polyfilled fallback |
| Node | the release on GitHub's `ubuntu-latest` runner | CI runs `wasm-pack test --node` and the Node examples there; no older Node is tested |

The native test suite runs on Linux, macOS and Windows in CI.

Which Rust version does what:

| Toolchain | Version | Used for |
| :--- | :--- | :--- |
| Minimum | 1.89.0 (`rust-version` in `Cargo.toml`) | The oldest that builds this crate; the MSRV job in CI builds on exactly it |
| Development | 1.98.0 (`rust-toolchain.toml`) | Every other check, in CI and in `scripts/gate.sh` |
| Nightly | 2026-10-13 | Fuzzing and branch coverage only; never needed to build |

Raising the minimum is a breaking change and is listed in the CHANGELOG.

---

## Quick Start

```javascript
import init, { parse, isWellFormed } from "oxml-wasm";

await init();

const doc = parse(`
  <catalogue>
    <book lang="en"><title>Dune</title><price>9.99</price></book>
    <book lang="fr"><title>Germinal</title><price>7.50</price></book>
  </catalogue>
`);

doc.rootName();                       // "catalogue"
doc.size;                              // node count (a property)
doc.queryText("//title");             // ["Dune", "Germinal"]
doc.queryCount("//book");             // 2
doc.queryValue("sum(//price)");       // "17.49"
doc.toXml();                          // the document back as XML

isWellFormed("<a>");                 // false
```

`parse` returns a `Document` that lives in WebAssembly memory. Call
`free()` on it when you are done with a large one; see
[Memory and lifetimes](#memory-and-lifetimes).

---

## The oxml-wasm ecosystem

`oxml-wasm` is one member of the oxml suite. All seven crates ship one
version number, in steps of 0.0.1.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`oxml`](https://github.com/sebastienrousseau/oxml) | The library: parser, tree, XPath 1.0 | Rust programs that read XML |
| [`xmlschema`](https://github.com/sebastienrousseau/xmlschema) | XSD validation | Checking a document against a schema |
| [`oxml-cli`](https://github.com/sebastienrousseau/oxml-cli) | The command line | Querying and formatting from a shell |
| **`oxml-wasm`** | **This crate: WebAssembly bindings** | **XML and XPath in a browser or Node** |
| [`oxml-mcp`](https://github.com/sebastienrousseau/oxml-mcp) | Model Context Protocol server | Giving an agent XML tools |
| [`oxml-lsp`](https://github.com/sebastienrousseau/oxml-lsp) | Language Server Protocol server | XML diagnostics in an editor |
| [`oxml-json`](https://github.com/sebastienrousseau/oxml-json) | JSON support for the language server | The language server's JSON layer |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Parsing | XML 1.0 and 1.1, namespaces resolved by URI | Available |
| Parsing | Well-formedness check without building a tree (`isWellFormed`) | Available |
| XPath 1.0 | Ten axes, 25 functions, all four value types | Available |
| XPath 1.0 | Namespace bindings passed with the query | Available |
| Output | Serialization back to XML (`toXml`) | Available |
| Tree | Node count and root element name | Available |
| Safety | No C toolchain, no `unsafe`, no network or filesystem access | Available |
| Tree | Returning node handles, mutation | Not yet |
| Validation | XSD validation | Not yet |
| Parsing | Streaming | Not yet |

---

## Ecosystem comparison

| | `oxml-wasm` | `DOMParser` | `fast-xml-parser` | `libxmljs` |
|---|---|---|---|---|
| Runs in a browser | Yes | Yes | Yes | No |
| Runs in Node | Yes | With a shim | Yes | Yes |
| XPath 1.0 | Yes | Yes | No | Yes |
| Returns a DOM | No | Yes | No (objects) | Yes |
| Consistent across browsers | Yes | No | Yes | n/a |
| Native code | Wasm | Browser | JavaScript | C++ addon |
| Fetches external entities | **Never** | No | No | Configurable |

`DOMParser` is already there and costs nothing to use. Reach for this
when you need behaviour that does not vary by browser, or when the same
queries have to run in Node and in a browser and give identical
answers.

This table is the complete matrix; there is no longer version of it
elsewhere.

### Migrating from `DOMParser`

#### From `DOMParser` and `document.evaluate`

| Browser API | `oxml-wasm` |
|---|---|
| `new DOMParser().parseFromString(s, "text/xml")` | `parse(s)` |
| checking for `<parsererror>` in the result | `parse` throws; or `isWellFormed(s)` |
| `doc.documentElement.tagName` | `doc.rootName()` |
| `doc.evaluate(e, doc, null, XPathResult.ORDERED_NODE_ITERATOR_TYPE, null)` | `doc.queryText(e)` |
| `doc.evaluate(e, doc, null, XPathResult.NUMBER_TYPE, null).numberValue` | `doc.queryValue(e)` |
| namespace resolver argument | pass `PREFIX=URI` bindings with the query |

The most useful difference is error reporting. `DOMParser` signals a
failure by returning a document containing a `<parsererror>` element,
whose shape differs between browsers; `parse` throws with a byte
offset.

The most awkward difference is that you get strings back, not nodes.
There is no DOM here to hand you.

---

## Benchmarks

```bash
cargo bench --bench core
```

The benchmark measures `src/core.rs` **natively**, not through
WebAssembly. That is deliberate: it isolates the parsing and query work
from the JavaScript boundary, so a change in one is not read as a
change in the other. What it cannot tell you is the cost of crossing
that boundary, which depends on your bundler and engine.

On a 129 KB document:

| Operation | Time |
|---|---:|
| `parse` | 4.7 ms |
| `isWellFormed` | 5.1 ms |
| `queryCount("//item")` | 0.55 ms |
| `queryText("//name")` | 0.44 ms |
| 100 × `queryCount` on one parsed document | 78 ms |

The last row is the point of the API's shape: parsing once and querying
a hundred times costs about as much as sixteen parses, so a caller that
re-parses per query pays for it. See
[Memory and lifetimes](#memory-and-lifetimes).

From one run on an Apple Silicon laptop that was **not** idle. These
describe the machine as much as the code; compare runs, not numbers.

### Bundle size

Not published here. A figure depends on the `wasm-pack` target,
`wasm-opt` settings, whether the XPath feature is enabled and what your
bundler strips, and quoting one number without all four is misleading.

Measure yours:

```bash
wasm-pack build --target web --release
ls -l pkg/*.wasm
```

The package always includes oxml's XPath engine; there is no build
option that leaves it out.

---

## Features

### Why this is possible at all

`libxml`-based crates cannot target WebAssembly without a libxml2
toolchain, which is most of the reason a browser-side XPath has not
been practical in Rust. `oxml` is pure Rust with no C dependency and no
`unsafe`, so it compiles to `wasm32-unknown-unknown` the same way any
other crate does.

That is the whole argument for this package. Everything else follows.

### API

#### `parse(source: string): Document`

Parses a document. Throws on malformed input; the message carries the
byte offset and what went wrong.

#### `isWellFormed(source: string): boolean`

Parses and discards, returning whether it succeeded. Use this when you
want a yes-or-no answer and do not need the tree — it avoids handing a
`Document` back across the boundary.

#### `Document`

| Method | Returns |
|---|---|
| `size` | Number of nodes (a property, not a method) |
| `rootName()` | The root element's local name, or `undefined` |
| `queryText(expr, ns?)` | `string[]` — the string-value of each matched node |
| `queryValue(expr, ns?)` | `string` — the expression's value, converted to a string |
| `queryCount(expr, ns?)` | `number` — how many nodes matched |
| `toXml()` | `string` — the document as XML |

`ns` is an optional array of `"PREFIX=URI"` strings — the same spelling
`oxml-cli` takes for `--ns`, so the two are learned once.

`queryText` is for node-sets. `queryValue` is for anything —
`count(//x)`, `sum(//price)`, `string(//title)`, a boolean — and
applies XPath's own conversion rules.

`queryText` on an expression that is *not* a node-set does not throw:
it returns a one-element array holding the converted value, so a caller
iterating the result still gets something. `queryCount` on the same
expression returns 0, because nothing was matched.

The three are separate rather than one method returning a tagged union,
because crossing the WebAssembly boundary costs a serialisation and a
union costs one on every call regardless of what the caller wanted.

> **Method names are camelCase in JavaScript.** `wasm-bindgen`
> converts `query_text` in the Rust source to `queryText` in the
> generated module. If you are reading the Rust code, add the
> conversion mentally.

### Memory and lifetimes

A `Document` holds memory inside the WebAssembly instance, not on the
JavaScript heap. `wasm-bindgen` cannot collect it for you: the
JavaScript garbage collector does not know how large it is and will not
run on its account.

**Call `free()` when you are done with a large document:**

```javascript
const doc = parse(largeXml);
try {
  const titles = doc.queryText("//title");
  // …
} finally {
  doc.free();
}
```

The generated class also implements `Symbol.dispose`, so on a runtime
with explicit resource management the `try`/`finally` collapses to:

```javascript
using doc = parse(largeXml);
const titles = doc.queryText("//title");
```

For a handful of small documents this does not matter. For a page that
parses a document per request, it is the difference between steady
memory and a slow leak.

### Errors

`parse` throws a `JsError`. The message is the library's, which
includes the byte offset:

```javascript
try {
  parse("<a></b>");
} catch (e) {
  console.error(e.message);  // 1:4: at byte 3: </b> closes <a>
}
```

The message leads with a line and column, counted in characters, then
the library's own message with its byte offset.

An invalid XPath expression throws from `query_*` rather than at parse
time, because the expression is compiled when it is used.

---

## Configuration

There is no runtime configuration object. What a caller chooses is the
build target, and the input limits are fixed:

- **Build target.** `wasm-pack build --target web`, `nodejs` or
  `bundler`, as in [Install](#install).
- **Parsing limits.** Every `parse` and `isWellFormed` uses oxml's
  `Limits::strict()`, including 8 MiB source and decoded-document
  limits. They are not adjustable from JavaScript.
- **XPath budgets.** Every query runs with fresh default work, node and
  string budgets, so one expensive query cannot starve the next.
- **Namespaces.** Bound per query, as an optional array of
  `"PREFIX=URI"` strings; see [API](#api).

---

## Examples

Runnable, and run in CI:

| Example | What it shows |
|---|---|
| [`examples/node/basic.mjs`](examples/node/basic.mjs) | Every method, with assertions |
| [`examples/node/errors.mjs`](examples/node/errors.mjs) | Malformed documents and invalid expressions |
| [`examples/node/memory.mjs`](examples/node/memory.mjs) | `free()`, and what happens without it |
| [`examples/web/index.html`](examples/web/index.html) | A browser page with no bundler |

---

## When not to use oxml-wasm

- **You need a DOM.** This returns strings. `DOMParser` returns nodes
  you can walk and modify.
- **`DOMParser` is enough.** It is already in the browser and costs no
  download.
- **You are only reading a small, known document.** A WebAssembly
  module is a lot of machinery for one `querySelector`-shaped job.
- **Documents are larger than the Wasm heap.** The whole tree is built
  in memory, inside a linear memory that has a ceiling.

---

## Development

```bash
./scripts/gate.sh
```

That runs everything CI runs, in the order that fails fastest: format,
clippy, tests, rustdoc, the `#![forbid(unsafe_code)]` check, the wasm
build, `wasm-pack build` and `wasm-pack test --node`, the generated
bindings check, the Node examples, the 95% coverage floor and an MSRV
build. It pins the toolchain rather than trusting
`rust-toolchain.toml`, because a `RUSTUP_TOOLCHAIN` in the environment
silently overrides that file and a lint that exists in one release and
not another then makes a green local run and a red CI one.

Without `wasm-pack` installed it says so and fails, rather than
skipping the steps quietly — a check that vanishes when a tool is
missing reports success over what it did not run.

The individual steps, if you want them one at a time:

```bash
cargo test --all-features     # the core logic, natively
cargo bench --bench core
wasm-pack test --node         # the bindings
wasm-pack build --target web
./examples/run-all.sh
```

The logic lives in `src/core.rs` and is tested natively, so most of the
behaviour is covered without a WebAssembly toolchain. `src/lib.rs` is
the thin `#[wasm_bindgen]` layer over it.

---

## Security

OpenSSF Scorecard runs on every push to `main` and weekly, and publishes
its score to the public service: the badge links to the full report.
The same results are kept as CI artifacts and as repository posture
findings in GitHub code scanning.

No network access, no filesystem access, external entities never
dereferenced, entity expansion bounded, `#![forbid(unsafe_code)]`.

Parsing uses `Limits::strict()` (including 8 MiB source and decoded
document limits), and every XPath evaluation has fresh default work,
node and string budgets. The runtime must still enforce linear-memory
and execution limits; sandboxing is not a denial-of-service guarantee.

See
<https://github.com/sebastienrousseau/oxml/blob/main/docs/SECURITY-MODEL.md>.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

- [API documentation](https://docs.rs/oxml-wasm)
- [User guide](https://oxmllib.com/wasm/): the WebAssembly chapter of
  the oxml family manual at oxmllib.com
- [ARCHITECTURE.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/ARCHITECTURE.md)
- [MEMORY.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/MEMORY.md)
- [MIGRATION-FROM-DOMPARSER.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/MIGRATION-FROM-DOMPARSER.md)
- [TESTING.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/TESTING.md)
- [CHANGELOG.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/CHANGELOG.md)
- [CONTRIBUTING.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/CONTRIBUTING.md)
- [SECURITY.md](https://github.com/sebastienrousseau/oxml-wasm/blob/main/SECURITY.md)
- [Dependencies](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/DEPENDENCIES.md): what each one is for
- [Migration](https://github.com/sebastienrousseau/oxml-wasm/blob/main/docs/MIGRATION-FROM-DOMPARSER.md)
- [Implementation plan](https://github.com/sebastienrousseau/oxml/blob/main/docs/IMPLEMENTATION-PLAN.md): one plan for the oxml family

### FAQ

#### Why strings instead of nodes?

Because every value crossing the WebAssembly boundary is copied, and a
node is only useful with the document it came from. Handing back node
handles would mean a call into Wasm for every property access — far
more expensive than returning the strings you were going to ask for
anyway.

If you need the structure, query for the parts you need.

#### How do I query a document with namespaces?

Bind the prefix with the query:

```javascript
doc.queryText("//m:item", ["m=urn:example"]);
```

The binding belongs to the *query*, not the document, so the same call
works against a document that spells the prefix differently — only the
URI has to match. An **unbound prefix throws** rather than silently
matching on the local part.

An **unprefixed** name test matches only nodes in no namespace, which
is XPath 1.0's rule and the same one `document.evaluate` follows. If
your document declares a default namespace, `//item` matches nothing —
bind a prefix to that URI.

`namespace-uri()` still works and needs no binding, which is useful
when you know the URI and not the prefix:

```javascript
doc.queryText("//*[namespace-uri()='urn:example' and local-name()='item']");
```

#### Do I have to call `free()`?

Not for small documents. For large ones, or for a page that parses
repeatedly, yes — see [Memory and lifetimes](#memory-and-lifetimes).

#### Does it work in a Web Worker?

Yes, and it is a good place for it: parsing a large document blocks
whatever thread it runs on.

#### Can it fetch a document over HTTP?

No. There is no network code in the module. Fetch it in JavaScript and
pass the string.

#### Is it safe against XXE?

Yes, structurally. The parser contains no code that opens a file or a
socket, so an external entity is never substituted with anything.

How it is *reported* depends on the library version: oxml 0.0.3
rejects the reference as an unknown entity, and 0.0.4 accepts the
declaration and expands it to nothing. Neither reads the file. The
example in `examples/node/errors.mjs` asserts the property rather than
the message, so it holds across both.

#### Why is `parse` throwing on a document my browser accepts?

Browsers are lenient in places the specification is not. `oxml` rejects
malformed documents rather than guessing — the message says which rule
and where. If you believe the document is well-formed and it is
rejected, that is a bug worth reporting.

#### Does it support XPath 2.0?

No. XPath 1.0, which is also what `document.evaluate` implements.

#### Which browsers?

Anything with WebAssembly: every current browser. There is no
polyfilled fallback.

---

## Stability guarantees

- **SemVer axis.** The crate is at `0.0.x`. Cargo and npm treat every
  `0.0.x` release as incompatible with the last, and so does this
  crate: any release may change the API. The CHANGELOG says what
  changed in each one.
- **Version lockstep.** Every crate in the oxml suite ships the same
  version, so `oxml-wasm` 0.0.22 is built against the oxml release the
  manifest pins exactly (`oxml = "=…"`), never a range.
- **Output stability.** Query results and error messages come from
  oxml and can change between releases. Do not parse error messages;
  test for the throw.
- **Minimum toolchain discipline.** Raising the Rust floor
  (`rust-version`, 1.89.0) is a change recorded in the CHANGELOG, and
  the gate builds the floor on every run, so it cannot drift by
  accident.

---

## License

Licensed under either of Apache-2.0 ([LICENSE-APACHE](LICENSE-APACHE))
or MIT ([LICENSE-MIT](LICENSE-MIT)), at your option.

### Acknowledgements

`oxml-wasm` exists because of work that came before it:

- **[wasm-bindgen](https://github.com/rustwasm/wasm-bindgen)** and
  **[wasm-pack](https://github.com/rustwasm/wasm-pack)** — the toolchain
  that makes a Rust crate a JavaScript package.
- **[lxml](https://lxml.de/)** and
  **[libxml2](https://gitlab.gnome.org/GNOME/libxml2)** — decades of
  hard-won correctness, and the yardstick for behaviour.
- **[W3C](https://www.w3.org/TR/1999/REC-xpath-19991116/)** — for the
  XPath 1.0 specification this follows.
