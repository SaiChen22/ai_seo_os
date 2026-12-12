# ADR 001 · Reuse at the provider boundary

Decision date 2026-12-12. Status accepted for local development only.

The evidence links refer to private local snapshots from the initial integration.

## Evidence and options

[24 upstream observations](../../artifacts/evidence/upstreams-20261212T213417.jsonl) record public repository URL, timestamp, archive status, latest push and license metadata. All returned 200 and none was marked archived. This is a maintenance signal only. No vulnerability certification, mainland network benchmark or blanket permission follows. Check pinned versions, third-party licenses and local terms before distribution.

| Boundary | Decision and trigger for reconsideration |
|---|---|
| Model routing | Use the [official Copilot SDK](https://github.com/github/copilot-sdk) in empty mode for development and the [OpenAI Python client](https://github.com/openai/openai-python) for a preauthorized compatible endpoint. Business code consumes evidence IDs and typed options. A single localhost process avoids proxy administration. [LiteLLM](https://github.com/BerriAI/litellm) is the first proxy candidate for heterogeneous providers, shared spend, retry and failover. Its [license](https://github.com/BerriAI/litellm/blob/main/LICENSE) has directory-specific exceptions. [New API](https://github.com/QuantumNous/new-api) is attractive for managed channels and groups. AGPL-3.0 and operating another network service need review. Neither proxy was installed or load-tested. |
| Structured reasoning | Pydantic models are already a dependency of the SDK. Pydantic AI and Vercel AI SDK add orchestration or another runtime for a single request. Reconsider for multi-step handoffs or streaming UI. LangGraph, OpenAI Agents SDK, Prefect and Temporal wait until durable jobs, interruption recovery or parallel execution justify their state and deployment costs. |
| Discovery | Reuse the project's bounded public fetch and robots checks. Beautiful Soup extracts visible labels only. Scrapy, Crawl4AI, Playwright and Trafilatura add little to two static pages. Reconsider only if authorized inputs require scheduling, browser rendering or article extraction. No bypass of access challenges. |
| NLP | Literal category overlap gives interpretable groups for ten records per board. Sentence Transformers, BERTopic and HDBSCAN need a larger labelled Chinese evaluation set, local model licensing and latency benchmarks. |
| Site and audit | A fixed escaped HTML template handles the current task. Astro and Next.js become useful for large content collections or persistent applications. Static checks cannot replace Lighthouse, performance testing or a live crawl. No live release. |
| Measurement | Reuse the local matched-block estimator. Umami, Matomo and [51.LA](https://v6.51.la/help-doc/) require separate review of hosting, identifiers, event attribution and authorization. Neither rankings nor heat substitute for landing sessions. Langfuse and MLflow become candidates when many runs need trace comparison. Redact before any external observability integration. |

## Validation

The [SDK authentication guide](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/authenticate) and [current package](https://pypi.org/project/microsoft-copilot-sdk/) informed setup. No standalone copilot command was found on PATH. The official Python package staged runtime v1.0.125 in the project. Runtime authentication resolved through gh-cli. [Individual billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing) describes auto selection for Student. The SDK reported an empty model list but two real structured development requests succeeded, each using one in-memory tool and yielding two usage events with model gpt-6-luna. This proves the tested path only. The SDK did not verify the user's subscription label. The quota field premium_interactions reported 200 entitlement and 0 used before and shortly after the first prompt. Counters may lag or use different units. Do not interpret these values as calls remaining, CNY or unlimited access.

The compatible adapter was exercised through an offline HTTP mock using the actual client. It requires strict JSON schema support. For Anthropic, Gemini, DeepSeek, Qwen, Kimi, GLM, OpenRouter or local models, use an authorized compatible route or implement a provider-specific adapter after an account-level smoke test. No live compatibility promise. Provider availability in mainland China, legal terms, data residency, prices, throughput and latency remain deployment-specific. Network failure and unknown entitlement stop the run. No automatic paid fallback, retries, streaming, global rate limiter or concurrent budget ledger.

## Post-test accounting

The [last quota snapshot](../../artifacts/evidence/account-20261212T214037Z.json) after the second test showed 99.9% remaining, 0 used and overage disabled. The [first](../../artifacts/evidence/account-20261212T213043Z.json) showed 100% remaining. No exact deduction, reset schedule or monetary cost can be established from these fields. Preserve the raw usage event units separately. No paid service was enabled.
