# AAIF Agentic Toolkit

**Open-source tooling for the Agentic AI Foundation (AAIF) projects: MCP, AGENTS.md, goose and agentgateway.**

[![Catalog CI](https://github.com/shriramkv/aaif-agentic-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/shriramkv/aaif-agentic-toolkit/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies: stdlib](https://img.shields.io/badge/dependencies-stdlib--first-brightgreen)

<!-- COUNTS:START -->
**30 open-source tools** across 4 AAIF projects: **15** Model Context Protocol · **7** AGENTS.md · **6** goose · **2** agentgateway
<!-- COUNTS:END -->

This repository is the front door to a suite of small, focused tools I maintain as an AAIF Ambassador. Each tool lives in its own repository with its own tests and CI. This hub explains what each one does, where it fits in the life of an agentic system, and how the pieces work together.

Most tools share the same design principles: standard-library-first Python 3.9+, MIT licensed, an A-F grade you can read at a glance, console / JSON / Markdown / shields.io badge output, and exit codes you can gate CI on.

## How the suite fits together

Agentic systems need the same discipline as any other production software. The tools follow that lifecycle: build it right, validate it, test it under stress, secure it, review every change, enforce policy at runtime, and observe what actually happened.

```mermaid
flowchart LR
    B[Build<br>create-mcp-server<br>agentsmd-init<br>mcp-mock-server] --> V[Validate<br>mcp-scorecard<br>mcp-conformance-kit<br>agentsmd-lint<br>goose-recipe-lint]
    V --> T[Test<br>mcp-fuzz<br>mcp-load-lab<br>goose-recipe-render]
    T --> S[Secure<br>mcp-server-audit<br>mcp-client-config-audit<br>goose-extension-audit<br>agentgateway-lint]
    S --> R[Review<br>mcp-surface-diff<br>mcp-replay<br>agentsmd-review<br>agentgateway-diff]
    R --> E[Enforce<br>mcp-guardrail-gateway<br>agentsmd-sync]
    E --> O[Observe<br>goose-session-report<br>gateway audit trail]
    O -. feedback .-> B
```

### Tools by stage and project

<!-- STAGES:START -->
| Stage | Model Context Protocol | AGENTS.md | goose | agentgateway |
|---|---|---|---|---|
| **Build** | `create-mcp-server`<br>`mcp-beyond-tools`<br>`mcp-mock-server`<br>`mcp-tool-catalog` | `agentsmd-init`<br>`agentsmd-mcp-bridge` | `goose-industrial-ops` |   |
| **Validate** | `mcp-conformance-kit`<br>`mcp-context-budget`<br>`mcp-prompts-resources`<br>`mcp-scorecard` | `agentsmd-coverage`<br>`agentsmd-lint`<br>`agentsmd-resolve` | `goose-recipe-graph`<br>`goose-recipe-lint` |   |
| **Test** | `mcp-fuzz`<br>`mcp-load-lab` |   | `goose-recipe-render` |   |
| **Secure** | `mcp-client-config-audit`<br>`mcp-server-audit` |   | `goose-extension-audit` | `agentgateway-lint` |
| **Review** | `mcp-replay`<br>`mcp-surface-diff` | `agentsmd-review` |   | `agentgateway-diff` |
| **Enforce** | `mcp-guardrail-gateway` | `agentsmd-sync` |   |   |
| **Observe** |   |   | `goose-session-report` |   |
<!-- STAGES:END -->

## Which tool do I need?

| If you want to... | Start with |
|---|---|
| Get one overall grade for an MCP server | [`mcp-scorecard`](https://github.com/shriramkv/mcp-scorecard), then follow its pointers to the deep-dive tools |
| Start a new MCP server the right way | [`create-mcp-server`](https://github.com/shriramkv/create-mcp-server) |
| Check an MCP server is safe before you install it | [`mcp-server-audit`](https://github.com/shriramkv/mcp-server-audit) |
| Check what your IDE or desktop client is actually wired to | [`mcp-client-config-audit`](https://github.com/shriramkv/mcp-client-config-audit) |
| Know whether an upgrade changed tool behaviour, not just schemas | [`mcp-surface-diff`](https://github.com/shriramkv/mcp-surface-diff) for the surface, [`mcp-replay`](https://github.com/shriramkv/mcp-replay) for behaviour |
| Block risky tool calls in production | [`mcp-guardrail-gateway`](https://github.com/shriramkv/mcp-guardrail-gateway) |
| Add AGENTS.md to a repo that has none | [`agentsmd-init`](https://github.com/shriramkv/agentsmd-init), then [`agentsmd-coverage`](https://github.com/shriramkv/agentsmd-coverage) |
| See which instructions an agent actually follows in a subfolder | [`agentsmd-resolve`](https://github.com/shriramkv/agentsmd-resolve) |
| Keep CLAUDE.md, Copilot, Cursor and other instruction files in sync | [`agentsmd-sync`](https://github.com/shriramkv/agentsmd-sync) |
| Review an AGENTS.md pull request for weakened rules | [`agentsmd-review`](https://github.com/shriramkv/agentsmd-review) |
| Validate a goose recipe library before sharing it | [`goose-recipe-lint`](https://github.com/shriramkv/goose-recipe-lint) and [`goose-recipe-graph`](https://github.com/shriramkv/goose-recipe-graph) |
| Check a goose recipe's extensions are safe to run | [`goose-extension-audit`](https://github.com/shriramkv/goose-extension-audit) |
| Stop an agentgateway config change from quietly removing auth | [`agentgateway-diff`](https://github.com/shriramkv/agentgateway-diff) |

## Quickstart

Every tool is a plain Python repository with no required dependencies. Clone the one you need and follow its README:

```bash
git clone https://github.com/shriramkv/mcp-scorecard
cd mcp-scorecard
# see README.md for the demo command and options
```

Each repository's README covers its options, CI gates and bundled samples.

## Full catalog

<!-- CATALOG:START -->
### Model Context Protocol (MCP) (15)

Build, test, grade, secure and enforce MCP servers and clients.

| Tool | Stage | What it does | Activity |
|---|---|---|---|
| [`create-mcp-server`](https://github.com/shriramkv/create-mcp-server) | Build | Scaffolds a lean, best-practice stdio MCP server that scores grade A on context budget by construction. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/create-mcp-server?label=) |
| [`mcp-beyond-tools`](https://github.com/shriramkv/mcp-beyond-tools) | Build | Explores MCP capabilities beyond tools. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-beyond-tools?label=) |
| [`mcp-mock-server`](https://github.com/shriramkv/mcp-mock-server) | Build | Zero-dependency configurable mock MCP server over stdio for testing MCP clients. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-mock-server?label=) |
| [`mcp-tool-catalog`](https://github.com/shriramkv/mcp-tool-catalog) | Build | Generates Markdown/HTML documentation of an MCP server's tools. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-tool-catalog?label=) |
| [`mcp-conformance-kit`](https://github.com/shriramkv/mcp-conformance-kit) | Validate | Spec-conformance test suite for live MCP servers. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-conformance-kit?label=) |
| [`mcp-context-budget`](https://github.com/shriramkv/mcp-context-budget) | Validate | Measures and grades the context-token cost of a server's tool surface. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-context-budget?label=) |
| [`mcp-prompts-resources`](https://github.com/shriramkv/mcp-prompts-resources) | Validate | Validates and grades the prompts and resources primitives of an MCP server. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-prompts-resources?label=) |
| [`mcp-scorecard`](https://github.com/shriramkv/mcp-scorecard) | Validate | Front door of the MCP suite: grades a server A-F across protocol, hygiene, docs, safety and latency, and points to the matching deep-dive tool. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-scorecard?label=) |
| [`mcp-fuzz`](https://github.com/shriramkv/mcp-fuzz) | Test | Throws malformed and adversarial JSON-RPC at a server and grades its robustness. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-fuzz?label=) |
| [`mcp-load-lab`](https://github.com/shriramkv/mcp-load-lab) | Test | Load and latency harness with percentiles, throughput and CI-gated thresholds. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-load-lab?label=) |
| [`mcp-client-config-audit`](https://github.com/shriramkv/mcp-client-config-audit) | Secure | Audits MCP client configs (Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, goose) for risky server wiring. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-client-config-audit?label=) |
| [`mcp-server-audit`](https://github.com/shriramkv/mcp-server-audit) | Secure | Static security audit for MCP servers: tool poisoning, schema laxity, misleading annotations. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-server-audit?label=) |
| [`mcp-replay`](https://github.com/shriramkv/mcp-replay) | Review | Records live sessions and replays them against a new build to catch behavioural drift. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-replay?label=) |
| [`mcp-surface-diff`](https://github.com/shriramkv/mcp-surface-diff) | Review | Snapshots and diffs a server's tool surface to catch breaking changes and rug pulls. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-surface-diff?label=) |
| [`mcp-guardrail-gateway`](https://github.com/shriramkv/mcp-guardrail-gateway) | Enforce | Policy-enforcing stdio proxy: allow/deny lists, rate limits, argument guards, redacted audit trail. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/mcp-guardrail-gateway?label=) |

### AGENTS.md (7)

Create, validate, measure, resolve, propagate and review AGENTS.md instructions across a codebase.

| Tool | Stage | What it does | Activity |
|---|---|---|---|
| [`agentsmd-init`](https://github.com/shriramkv/agentsmd-init) | Build | Scaffolds an AGENTS.md from a repository scan. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-init?label=) |
| [`agentsmd-mcp-bridge`](https://github.com/shriramkv/agentsmd-mcp-bridge) | Build | Bridges AGENTS.md and MCP. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-mcp-bridge?label=) |
| [`agentsmd-coverage`](https://github.com/shriramkv/agentsmd-coverage) | Validate | Finds code directories and package boundaries with no governing AGENTS.md. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-coverage?label=) |
| [`agentsmd-lint`](https://github.com/shriramkv/agentsmd-lint) | Validate | Validates a single AGENTS.md file. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-lint?label=) |
| [`agentsmd-resolve`](https://github.com/shriramkv/agentsmd-resolve) | Validate | Computes the effective AGENTS.md an agent sees at any path, with provenance. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-resolve?label=) |
| [`agentsmd-review`](https://github.com/shriramkv/agentsmd-review) | Review | Rule-level semantic diff of two AGENTS.md versions for pull-request review. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-review?label=) |
| [`agentsmd-sync`](https://github.com/shriramkv/agentsmd-sync) | Enforce | Propagates a canonical AGENTS.md into CLAUDE.md, Copilot, Cursor, Windsurf, Cline and Gemini instruction files. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentsmd-sync?label=) |

### goose (6)

Lint, graph, render and audit goose recipes, and make sense of goose sessions.

| Tool | Stage | What it does | Activity |
|---|---|---|---|
| [`goose-industrial-ops`](https://github.com/shriramkv/goose-industrial-ops) | Build | goose applied to industrial operations. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-industrial-ops?label=) |
| [`goose-recipe-graph`](https://github.com/shriramkv/goose-recipe-graph) | Validate | Maps and validates sub-recipe dependencies across a recipe library, with Mermaid and DOT output. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-recipe-graph?label=) |
| [`goose-recipe-lint`](https://github.com/shriramkv/goose-recipe-lint) | Validate | Validates the shape of a single goose recipe file. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-recipe-lint?label=) |
| [`goose-recipe-render`](https://github.com/shriramkv/goose-recipe-render) | Test | Renders a recipe to its concrete artifact for golden-file snapshot testing. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-recipe-render?label=) |
| [`goose-extension-audit`](https://github.com/shriramkv/goose-extension-audit) | Secure | Audits the extensions block of goose recipes for risky commands, code and secrets. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-extension-audit?label=) |
| [`goose-session-report`](https://github.com/shriramkv/goose-session-report) | Observe | Summarises goose session JSONL logs. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/goose-session-report?label=) |

### agentgateway (2)

Catch insecure agentgateway configurations and security regressions between config versions.

| Tool | Stage | What it does | Activity |
|---|---|---|---|
| [`agentgateway-lint`](https://github.com/shriramkv/agentgateway-lint) | Secure | Static linter for agentgateway configs: structure plus security and hygiene rules. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentgateway-lint?label=) |
| [`agentgateway-diff`](https://github.com/shriramkv/agentgateway-diff) | Review | Detects security regressions between two agentgateway config versions. | ![last commit](https://img.shields.io/github/last-commit/shriramkv/agentgateway-diff?label=) |
<!-- CATALOG:END -->

## Using the suite in CI

Because every tool returns a meaningful exit code, you can chain them as quality gates in a single workflow. A typical MCP server pipeline runs, in order: `mcp-scorecard` with a minimum grade, `mcp-server-audit` for security findings, `mcp-fuzz` failing on any crash, and `mcp-surface-diff` against a committed baseline snapshot so breaking changes never merge unnoticed.

See each tool's README for the exact flags.

## Maintaining this hub

The catalog tables above are generated from [`catalog.json`](catalog.json). To add a tool, add an entry there and run:

```bash
python scripts/build_readme.py                  # regenerate README.md
python scripts/build_readme.py --check          # what CI runs
python scripts/build_readme.py --verify-remote  # confirm every repo exists on GitHub
```

## About

Maintained by **Dr. Shriram K. Vasudevan**, AAIF Ambassador, author of 54+ technical books including *Agentic AI: Foundations, architectures and enterprise deployment* (IET), and Fellow of IEI and IETE.

[GitHub](https://github.com/shriramkv) · [LinkedIn](https://linkedin.com/in/shriramkvasudevan) · [X](https://x.com/shriramkv)

The Agentic AI Foundation is a Linux Foundation project. This toolkit is an independent community contribution and is not an official AAIF product.

## License

MIT. See [LICENSE](LICENSE). Each tool carries its own licence file.
