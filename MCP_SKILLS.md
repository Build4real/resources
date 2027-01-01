# MCP & Agent Skills — build, test, ship

**Source check: January 1, 2027.** A practical Build4Real path for contributors from beginners to agent engineers. See the [canonical catalog](data/catalog.json), [ordered curriculum](CURRICULUM.md), and the [original Build Lab practice skills](https://github.com/Build4real/build-lab/tree/main/skills).

This guide is a learning path, not a protocol specification, list of endorsements, claim of SDK certification or installation of any external skill. Every exercise uses invented data, local fixtures or an explicitly labeled simulation. Optional model inference and hosted APIs may require credentials, hardware or money. GitHub Pages remains a static portal; it does not connect to an MCP endpoint or install skills on your behalf.

## Different pieces of an agent stack

| Layer | Purpose | First artifact |
|---|---|---|
| [AGENTS.md](https://agents.md/) | Project-scoped setup, tests and coding conventions. Scope/precedence depends on the agent client. | Root and nested guidance for two fictional packages. |
| [Agent Skills](https://agentskills.io/specification) | Reusable, task-specific workflows packaged in directories with `SKILL.md` and optional support files. | One read-only workflow with trigger and non-trigger test cases. |
| [MCP](https://modelcontextprotocol.io/specification/2026-07-28) | Wire protocol connecting a host, client and server to tools, resources and prompts. | A typed local read-only tools server on a supported SDK. |
| [Skills over MCP](https://modelcontextprotocol.io/extensions/skills/overview) | Optional extension for skill discovery and content retrieval from an MCP server. | Synthetic manifests, origin identity and digest-based verification. |
| [A2A](https://a2a-protocol.org/latest/) | Agent-to-agent interoperability using task/message contracts and artifacts. | Two loopback test agents with bounded task lifecycle. |
| [Runtime harness](https://openai.com/index/harness-engineering/) | State, tool policy, approvals, budgets, cancellation, replay, audits and evaluation around the model and integrations. | Deterministic mocked tool execution with a denied-action test. |

A skill can explain *how* to use a tool but cannot authorize its use. A server can report capabilities but cannot prove that its actions are safe. A2A delegation adds another trust boundary. An owning host must enforce user permission and resource limits regardless of any instruction, tool description or model confidence.

## What is current?

- MCP revision [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): self-contained, stateless protocol requests and per-request capability declaration in the new revision. Do not combine legacy session assumptions with modern envelopes. Read [the release overview](https://blog.modelcontextprotocol.io/posts/2026-07-28/) and use the [SDK coverage table](https://modelcontextprotocol.io/docs/2026-07-28/sdk) for actual revisions supported by a language.
- The [TypeScript SDK v2 docs](https://ts.sdk.modelcontextprotocol.io/v2/) identify the stable line for that revision and document separate client/server packages. The SDK v1 imports are different; pin a release and consult its own docs. For Python use its [official repository](https://github.com/modelcontextprotocol/python-sdk) to select a compatible release.
- [Skills over MCP](https://modelcontextprotocol.io/extensions/skills/overview) and [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) are optional, not universal capabilities. Use negotiation and check current host/SDK support before relying on them. The former uses explicit skill metadata/manifest discovery and resource reads; the latter provides host-rendered interactive resources within controlled UI boundaries.
- The [A2A project's Python SDK tutorial](https://a2a-protocol.org/latest/tutorials/python/) provides an echo-implementation route without needing an LLM. Use the same SDK/spec release in both peers.

## Source and license index

Links below are original upstream repositories or documentation, not install commands. Repository license does not automatically apply to linked services, model weights, contributed skill bundles or other dependencies. For example, the MCP project is relicensing: some main-branch repositories retain MIT contributions while newer work uses Apache-2.0 and documentation contributions use CC-BY-4.0. Review the license at the exact release you use rather than relying on an old README badge.

| Tool | Original source | Checked repository license |
|---|---|---|
| MCP Python SDK | [Repository](https://github.com/modelcontextprotocol/python-sdk) | [MIT](https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE) |
| MCP TypeScript SDK | [v2 documentation](https://ts.sdk.modelcontextprotocol.io/v2/) | [MIT / Apache-2.0 transition](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/LICENSE) |
| MCP Inspector | [Documentation](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector) | [MIT / Apache-2.0 transition](https://github.com/modelcontextprotocol/inspector/blob/main/LICENSE) |
| MCP Registry | [Registry](https://registry.modelcontextprotocol.io/) | [MIT / Apache-2.0 transition](https://github.com/modelcontextprotocol/registry/blob/main/LICENSE) |
| Skills over MCP | [Specification overview](https://modelcontextprotocol.io/extensions/skills/overview) | [Apache-2.0](https://github.com/modelcontextprotocol/ext-skills/blob/main/LICENSE) |
| MCP Apps | [Documentation](https://modelcontextprotocol.io/extensions/apps/overview) | [MIT / Apache-2.0 transition](https://github.com/modelcontextprotocol/ext-apps/blob/main/LICENSE) |
| Agent Skills | [Format specification](https://agentskills.io/specification) | [Apache-2.0](https://github.com/agentskills/agentskills/blob/main/LICENSE) |
| AGENTS.md | [Format guidance](https://agents.md/) | [MIT](https://github.com/agentsmd/agents.md/blob/main/LICENSE) |
| A2A SDK (Python) | [SDK tutorial](https://a2a-protocol.org/latest/tutorials/python/) | [Apache-2.0](https://github.com/a2aproject/a2a-python/blob/main/LICENSE) |
| GitHub MCP Server | [Repository and toolsets](https://github.com/github/github-mcp-server) | [MIT](https://github.com/github/github-mcp-server/blob/main/LICENSE) |
| goose | [Official docs](https://goose-docs.ai/) | [Apache-2.0](https://github.com/aaif-goose/goose/blob/main/LICENSE) |
| agentgateway | [Official docs](https://agentgateway.dev/docs/) | [Apache-2.0](https://github.com/agentgateway/agentgateway/blob/main/LICENSE) |
| OpenAI Agents SDK | [Official docs](https://openai.github.io/openai-agents-python/) | [MIT](https://github.com/openai/openai-agents-python/blob/main/LICENSE) |
| Google ADK (Python) | [Official docs](https://adk.dev/) | [Apache-2.0](https://github.com/google/adk-python/blob/main/LICENSE) |
| Pydantic AI | [Official docs](https://pydantic.dev/docs/ai/overview/) | [MIT](https://github.com/pydantic/pydantic-ai/blob/main/LICENSE) |
| smolagents | [Official docs](https://huggingface.co/docs/smolagents/index) | [Apache-2.0](https://github.com/huggingface/smolagents/blob/main/LICENSE) |
| Microsoft Agent Framework | [Official repo](https://github.com/microsoft/agent-framework) | [MIT](https://github.com/microsoft/agent-framework/blob/main/LICENSE) |
| Inspect AI | [Official docs](https://inspect.aisi.org.uk/) | [MIT](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/LICENSE) |

The official MCP registry describes server metadata. It is not a security audit, license review or authorization to connect. Inspect the original source, release digest, permissions and dependency chain before adopting any listed server.

## Beginner lab — design one reusable skill

Create a folder `fixture-review/` with this original starter `SKILL.md`; no extra files or executable scripts are necessary.

```markdown
---
name: fixture-review
description: Summarize validation results for invented local CSV fixtures. Use only when explicitly reviewing a synthetic fixture report.
---

# Fixture review

1. Use only the synthetic validation report supplied with the task.
2. Report row counts and error categories; do not copy raw cells.
3. If input is absent, ask for a fixture report.
4. Do not run shell commands, connect accounts or modify files.
5. Return counts, limitations and a suggested next test.
```

Test by giving the procedure a synthetic result such as `{"rows": 6, "invalid": 2}` and checking that the summary preserves both counts. Other tasks (e.g. composing a job email or changing an account) are non-triggers. Check metadata against the [specification](https://agentskills.io/specification). The upstream reference validator exposes `skills-ref validate ./fixture-review`; use an inspected, pinned installation in an isolated environment. Format validation says nothing about safety or whether a model follows instructions.

**Acceptance:** correct directory/frontmatter naming; meaningful trigger and non-trigger cases; no file mutation, credential collection, network or raw personal data. The snippet itself is a documentation example, not a certification result.

## Intermediate lab — build and inspect a local MCP server

Start with Build4Real’s [runnable local MCP starter](https://github.com/Build4real/build-lab/tree/main/reference/mcp-starter), which uses the official Python SDK v2.4.1, hash-locked dependencies, a synthetic project catalog, and tests against in-memory and real stdio clients. Tested on Python 3.12 and 3.15; not a production server or universal conformance claim.

1. Choose one supported SDK and pin its exact version; record compatible protocol revision and license. Use the [official build guidance](https://modelcontextprotocol.io/docs/2026-07-28/sdk).
2. Create invented fixtures for three software tools, with schema fields `id`, `license` and `topic`.
3. Expose only two functions: list matching fixture IDs and return one matching tool's metadata. Validate type, length and lookup keys.
4. Run via local stdio or loopback only. Use a compatible [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector) in an isolated test environment. Test malformed arguments, unknown tool, disconnect and timeout. Never send credentials or production data to an inspector.
5. Report observed tool contracts and exact dependency versions. If no compatible SDK is installed, a local function fixture can test business logic but is **not** an MCP interoperability test.

**Acceptance:** two discoverable, schema-checked read-only tools; explicit invalid-input errors; no mutation, network connection outside loopback or sensitive log contents.

## Advanced lab — verify a skill, not just its name

Optional Skills over MCP support should never cause blind activation. An application must track the origin and URI together, compare metadata to its manifest, and verify file size and digest before loading content. A digest can detect changed bytes but cannot establish that instructions are trustworthy. Reject mismatched files, unexpected origins, permission changes and unapproved executable content.

The following original, dependency-free **toy verifier** models only the byte-integrity rule for one invented file. It neither negotiates MCP nor parses a remote skill, executes code or makes requests.

```python
import hashlib

def matches_fixture(raw, expected_size, expected_digest):
    return (len(raw) == expected_size
            and hashlib.sha256(raw).hexdigest() == expected_digest)

approved = b"fixture content"
digest = hashlib.sha256(approved).hexdigest()
assert matches_fixture(approved, len(approved), digest)
assert not matches_fixture(b"changed content", len(approved), digest)
assert not matches_fixture(approved + b"!", len(approved), digest)
print("3 integrity fixture checks passed")
```

Extend into the [catalog's skill-audit brief](data/catalog.json): retain origin, allowed paths and validated metadata, reject extra or traversal-like entries, and record a fresh user approval when the retained manifest changes. Follow the actual [Skills extension requirements](https://modelcontextprotocol.io/extensions/skills/overview) for real protocol implementation. Never run an arbitrary downloaded script, and do not mistake `allowed-tools` metadata for user permission.

For MCP Apps, prefer a fictional issue-count chart rendered in an isolated extension-compatible local host. Test accessible text fallback and deny unneeded origins/capabilities. For A2A, run a loopback echo, then test state, bounded retry and cancellation. Add a deterministic regression evaluation on an invented task dataset before attaching a model.

## Ship checklist

- Clear contribution scope, upstream license, pinned dependencies and verified entry points.
- Local read-only default; separate explicit, action-specific approval for side effects.
- Synthetic fixtures and no private data, secrets, real accounts or hidden telemetry.
- Denied capability, wrong-origin, invalid inputs, timeout, duplicate/retry and cancellation tests as applicable.
- Failure reason, reproducible commands, limitations and test evidence in the README or PR.
- Document actual SDK and host versions. No claim that a mock passed upstream conformance.
- Respect maintainer policies, contributor terms and AI-disclosure requirements. Do not coordinate or publish automatically.

Original Build4Real prose and examples are MIT-licensed; third-party project terms are independent. No endorsement or certification is implied.
