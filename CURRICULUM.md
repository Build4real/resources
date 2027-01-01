# Build4Real learning curriculum

Start with foundations or join at the level that matches your demonstrable skills. Every module has official source references, a practical artifact, synthetic-data safeguards, prerequisites and acceptance criteria in the [canonical catalog](data/catalog.json). The sequence is flexible within prerequisite order. No paid cloud account, subscription, hosted model or GPU is required; use mock fixtures or tiny local examples and verify licenses separately.

For a focused journey through agent conventions, reusable skills, MCP and A2A, see the [MCP & Agent Skills builder guide](MCP_SKILLS.md).

## How to ship each module

1. Read the source and reproduce the smallest example locally.
2. Build the artifact and verify its acceptance criteria with invented records.
3. Write reproducible run commands, limitations, tests and a short demo.
4. Review existing issues before proposing work; no auto-assignment, certification, official endorsement or guaranteed hiring.

Agent **runtime harness** modules teach typed tools, event/replay state, sandbox boundaries, explicit approval, budgets, cancellation, evaluation and trace debugging. The **delivery harness** tests promotion and rollback; Harness CI/CD is an optional provider, not a required dependency.

## Beginner

| Module | Artifact | Reference |
|---|---|---|
| CS and computational thinking | A small algorithm notebook and runnable exercises | [Documentation](https://cs50.harvard.edu/x/) |
| Linux shell and files | Repeatable local shell lab | [Documentation](https://www.gnu.org/software/bash/manual/bash.pdf) |
| Git and open-source workflow | Local Git repo with small branches | [Documentation](https://git-scm.com/book/en/v2) |
| Python fundamentals | Runnable CSV analysis CLI | [Documentation](https://docs.python.org/3/tutorial/) |
| JavaScript fundamentals and typed boundaries | Browser utility with testable modules | [Documentation](https://developer.mozilla.org/en-US/docs/Learn_web_development) |
| SQL and relational modeling | Local SQL report and seed script | [Documentation](https://www.sqlite.org/quickstart.html) |
| Testing and debugging | Tests and defect reproduction notes | [Documentation](https://docs.pytest.org/en/stable/) |
| HTML, CSS and accessible UI | Accessible fictional service form | [Documentation](https://developer.mozilla.org/en-US/docs/Learn_web_development) |
| AGENTS.md: repository guidance | Reviewed AGENTS.md and scope walkthrough | [Documentation](https://agents.md/) |

## Intermediate

| Module | Artifact | Reference |
|---|---|---|
| HTTP, REST and API design | Local CRUD API with synthetic records | [Documentation](https://fastapi.tiangolo.com/tutorial/) |
| PostgreSQL and transactions | Transactional local service database | [Documentation](https://www.postgresql.org/docs/current/tutorial.html) |
| Data engineering, ETL and schema validation | Local extract-transform-load pipeline, schema tests and runbook | [Documentation](https://pandas.pydata.org/docs/getting_started/index.html) |
| Frontend state and components | Responsive local dashboard | [Documentation](https://react.dev/learn) |
| Containers and local reproducibility | Rootless service image with instructions | [Documentation](https://docs.docker.com/learn/) |
| CI and release engineering | CI workflow and artifact checksum notes | [Documentation](https://docs.github.com/en/actions) |
| Cloud and infrastructure fundamentals | Deployment manifest and runbook | [Documentation](https://kubernetes.io/docs/tutorials/) |
| Agent Skills: author and review SKILL.md | Portable skill directory and fixture review report | [Documentation](https://agentskills.io/specification) |
| MCP foundations: hosts, clients and servers | Protocol flow diagram and JSON fixture tests | [Documentation](https://modelcontextprotocol.io/specification/2026-07-28) |
| ML math and data preparation | Reproducible feature-preparation notebook | [Documentation](https://numpy.org/doc/stable/user/absolute_beginners.html) |
| Classical machine learning | ML experiment report plus runnable script | [Documentation](https://scikit-learn.org/stable/user_guide.html) |
| Neural networks and deep learning | Runnable CPU training example | [Documentation](https://docs.pytorch.org/tutorials/) |

## Advanced

| Module | Artifact | Reference |
|---|---|---|
| Computer vision and multimodal AI | Local vision/multimodal benchmark with generated fixtures | [Documentation](https://huggingface.co/learn/computer-vision-course/unit0/welcome/welcome) |
| Audio and voice AI fundamentals | Reproducible synthetic audio feature and transcript-adapter demo | [Documentation](https://huggingface.co/learn/audio-course/chapter0/introduction) |
| Transformers and tokenization | Offline transformer learning notebook | [Documentation](https://huggingface.co/learn/llm-course/chapter1/1) |
| Model adaptation, fine-tuning and licensing | Local adaptation experiment or clearly marked simulation report | [Documentation](https://huggingface.co/docs/peft/index) |
| LLM inference and structured output | Generation adapter with no paid API required | [Documentation](https://github.com/ggml-org/llama.cpp) |
| Inference performance and quantization | Local reproducible inference benchmark and trade-off report | [Documentation](https://github.com/ggml-org/llama.cpp) |
| Retrieval-augmented generation | Local document Q&A benchmark | [Documentation](https://qdrant.tech/documentation/) |
| Typed tools and function calling | Deterministic tool runner with test fixtures | [Documentation](https://docs.pydantic.dev/latest/) |
| Stateful workflows and agents | Deterministic multi-step workflow | [Documentation](https://docs.langchain.com/oss/python/langgraph/overview) |
| Model Context Protocol (MCP): client/server lab | Local MCP server and mock client | [Documentation](https://modelcontextprotocol.io/specification/2026-07-28) |
| MCP Apps: embedded interactive views | Local dashboard and host-capability test report | [Documentation](https://modelcontextprotocol.io/extensions/apps/overview) |
| A2A: agent-to-agent interoperability | Two local mock agents and contract tests | [Documentation](https://a2a-protocol.org/latest/) |
| Agent harness: state and deterministic replay | Offline harness with trace file and replay command | [Documentation](https://openai.com/index/harness-engineering/) |
| Agent harness: sandbox and approvals | Policy-aware local mock tool harness | [Documentation](https://owasp.org/projects/top-10-for-large-language-model-applications) |
| MCP security: least-privilege gateway and server | Gateway policy matrix, fixtures and denial tests | [Documentation](https://agentgateway.dev/docs/) |
| Skills over MCP: manifests and verified loading | Mock extension host verification harness | [Documentation](https://modelcontextprotocol.io/extensions/skills/overview) |
| Agent harness: budgets and cancellation | Budgeted harness benchmark | [Documentation](https://docs.python.org/3/library/asyncio.html) |
| Eval harness and regression benchmark | Reproducible evaluation harness | [Documentation](https://inspect.aisi.org.uk/) |
| Agent Skills: trigger, behavior and regression evaluation | Versioned trigger/behavior regression suite | [Documentation](https://agentskills.io/specification) |
| Production observability and safety | Local observability and redaction demo | [Documentation](https://opentelemetry.io/docs/) |
| Delivery harness and CI/CD | Local pipeline, evidence archive and release runbook | [Documentation](https://developer.harness.io/docs/continuous-integration/) |

## Build Lab projects

- [Reproducible ML training/evaluation](https://github.com/Build4real/build-lab/issues/9)
- [Deterministic approval-aware mock-agent harness](https://github.com/Build4real/build-lab/issues/10)

- [Original local-first Agent Skills practice pack](https://github.com/Build4real/build-lab/tree/main/skills)

See also the [source-backed problem bank](data/catalog.json) and [Build Lab](https://github.com/Build4real/build-lab). All issue claims and publication are subject to repository review.
