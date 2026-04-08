---
title: "Technical Strategy Research — AI Strategy & Architecture"
created: "2026-03-30"
status: "research"
purpose: "Inform AI agent definitions for Strategy Advisor and Technical Architect roles"
---

# Technical Strategy Research: DndMaster Productionization

Research findings for an AI Strategy Advisor and Technical Architect supporting an early-stage AI-first SaaS startup with a 3-month MVP timeline, 2 experienced devs, and a validated PoC.

---

## 1. Self-Hosted LLM vs API Cost Comparison

### 1.1 Open-Source Model Candidates for Structured Extraction

| Model | Parameters | Context | Structured Output Quality | Notes |
|-------|-----------|---------|--------------------------|-------|
| **Llama 3.3 70B** | 70B | 128K | Good — strong instruction following, decent at schema-constrained output | Best open-source general-purpose model for extraction tasks |
| **Llama 3.1 405B** | 405B | 128K | Very good — approaches Claude Sonnet quality on structured tasks | Requires massive GPU allocation; cost advantage over API erodes |
| **Mistral Large 2** | ~123B | 128K | Good — strong at structured output, weaker on nuanced narrative understanding | Good value tier but fantasy-domain extraction is a weak spot |
| **Qwen 2.5 72B** | 72B | 128K | Good — competitive with Llama 3.3 on benchmarks | Strong multilingual, less battle-tested for English-only domain extraction |
| **DeepSeek-V3** | 671B MoE | 128K | Very good — competitive with frontier models on reasoning tasks | MoE architecture means lower active parameters, but still needs substantial GPU |
| **Mixtral 8x22B** | 176B MoE | 64K | Moderate — good for simpler extraction, struggles with complex entity resolution | Cost-effective for utility tasks (Haiku replacement) |

**Key quality assessment:** For DndMaster's 11-lens extraction pipeline, the task requires:
- Fantasy-domain entity recognition (made-up proper nouns, fantasy races, spell names)
- Cross-reference reasoning (is "the old man in the tavern" the same as "Devrone"?)
- Temporal reasoning (this fact supersedes that fact from 3 sessions ago)
- Schema-constrained structured output (JSON with typed relationships)
- Nuance detection (DM secrets, unreliable narrator signals, contested facts)

**Honest assessment:** No open-source model available today matches Claude Opus for the full extraction pipeline. The 1.7-2.6x fact differential between Opus and Sonnet is already documented — open 70B models will fall further behind Opus on nuanced extraction. However:
- Llama 3.3 70B can likely match or approach **Sonnet-level** quality for well-defined, schema-constrained extraction lenses (inventory, location hierarchy, timeline events)
- No open model reliably matches Opus on the **hard lenses** (entity resolution, relationship inference, DM-secret detection, temporal supersession)
- Fine-tuning on DndMaster's existing 1,600+ structured facts could close the gap for domain-specific extraction — but this requires investing in a fine-tuning pipeline

### 1.2 GPU Hosting Costs vs API Costs

#### GPU Hosting (Self-Hosted Inference)

| Provider | GPU | $/hr | VRAM | Can Run | Notes |
|----------|-----|------|------|---------|-------|
| **RunPod** | A100 80GB | ~$1.64/hr | 80GB | 70B (quantized) | Spot pricing can drop to ~$1.00/hr |
| **RunPod** | H100 80GB | ~$3.29/hr | 80GB | 70B (full), 405B (quantized multi-GPU) | Best price-performance for inference |
| **Lambda** | H100 80GB | ~$2.49/hr | 80GB | Same as RunPod | Reserved pricing available for committed use |
| **AWS (p5.xlarge)** | H100 80GB | ~$4.15/hr | 80GB | Same | On-demand; reserved instances ~40% less |
| **AWS (p4d.24xlarge)** | 8x A100 40GB | ~$32.77/hr | 320GB total | 405B quantized | Overkill for most configs |
| **Together.ai** | Serverless | Per-token | N/A | Llama 3.3 70B: ~$0.88/M input, $0.88/M output | Managed inference — no GPU management |
| **Fireworks.ai** | Serverless | Per-token | N/A | Llama 3.3 70B: ~$0.90/M input, $0.90/M output | Similar to Together |
| **Groq** | LPU | Per-token | N/A | Llama 3.3 70B: ~$0.59/M input, $0.79/M output | Fastest inference, limited model selection |

#### API Costs (Anthropic Claude)

| Model | Input ($/M tokens) | Output ($/M tokens) | Batch API Discount |
|-------|--------------------|--------------------|-------------------|
| **Claude Opus 4** | $15.00 | $75.00 | 50% off (batch) |
| **Claude Sonnet 4** | $3.00 | $15.00 | 50% off (batch) |
| **Claude Haiku 3.5** | $0.80 | $4.00 | 50% off (batch) |

#### Cost Comparison at DndMaster's Scale

**Per-session baseline:** ~1.5-2M tokens (8 Opus + 3 Sonnet extract, mixed ingest, Haiku trim)

Estimated per-session API cost breakdown:
- 8 Opus lenses: ~1.2M tokens × heavy output ratio → ~$25-40/session
- 3 Sonnet lenses: ~0.3M tokens → ~$3-5/session
- Haiku trim/utility: ~0.2M tokens → ~$0.50-1/session
- **Total per session: ~$28-46 at list price, ~$14-23 with batch API**

| Scale | Sessions/mo | API Cost (list) | API Cost (batch) | Self-hosted 70B (RunPod H100) | Self-hosted via Together/Fireworks |
|-------|-------------|----------------|-----------------|-------------------------------|-----------------------------------|
| 100 campaigns | ~200 | $5,600-9,200 | $2,800-4,600 | ~$2,400 (dedicated) | ~$800-1,200 |
| 500 campaigns | ~1,000 | $28,000-46,000 | $14,000-23,000 | ~$4,800 (2x H100) | ~$4,000-6,000 |
| 1,500 campaigns | ~3,000 | $84,000-138,000 | $42,000-69,000 | ~$9,600 (4x H100) | ~$12,000-18,000 |

**Critical caveat on self-hosted numbers:** These assume replacing Opus with a 70B open model. The quality drop means you're comparing apples to oranges. If the 1.7-2.6x fact differential translates to user-perceived quality, cheaper extraction that misses half the facts is not actually cheaper — it's a worse product.

### 1.3 Recommended Strategy

**Short-term (MVP, 0-6 months):** Stay on Claude API. Use batch API for all non-real-time extraction (50% savings). Use multi-model routing (Opus for hard lenses, Sonnet for structured lenses, Haiku for utility). Do not invest in self-hosted infrastructure — it's a distraction from product-market fit.

**Medium-term (6-12 months):** Benchmark open models against your extraction pipeline using accumulated ground truth data. If a fine-tuned 70B can match Sonnet on 3-4 lenses, migrate those lenses to managed inference (Together/Fireworks) for 70-80% cost reduction on those lenses.

**Long-term (12+ months):** Hybrid architecture — frontier API models for quality-critical extraction, fine-tuned open models for structured/routine extraction, self-hosted only if volume justifies dedicated GPUs (roughly >$10K/mo in inference spend on a single model).

---

## 2. Build vs Buy for Each Component

### 2.1 Pipeline Orchestration

| Option | Fit | Pros | Cons | Verdict |
|--------|-----|------|------|---------|
| **LangGraph** | High | Built for LLM agent workflows, native streaming, checkpointing, human-in-the-loop patterns | Relatively new, LangChain ecosystem lock-in, debugging can be opaque | **Strong candidate for extraction pipeline** |
| **Custom Python (asyncio + task queues)** | High | Full control, no abstraction tax, team already knows Python | Must build retry logic, state management, monitoring from scratch | **Viable if team prefers simplicity** |
| **Temporal** | Medium | Battle-tested workflow orchestration, excellent retry/replay, durable execution | Heavy for a 2-person team, steep learning curve, Java/Go-centric (Python SDK exists but less mature) | **Overkill for MVP** |
| **Prefect** | Medium | Good Python-native orchestration, decent UI for monitoring | More ETL-oriented than LLM-workflow-oriented, less natural for streaming/agent patterns | **Awkward fit** |
| **Celery + Redis** | Medium | Well-known, simple task queue, good for async job processing | Not workflow-native — you'd build orchestration on top of task queues | **Good for job queue layer, not orchestration** |

**Recommendation:** LangGraph for the extraction pipeline orchestration (it's purpose-built for multi-agent LLM workflows), with a simple task queue (Celery/Redis or even a Postgres-backed queue) for job management (scheduling, retries, status tracking). If LangGraph feels too heavy, a custom Python orchestrator with explicit state machines is the fallback — the extraction pipeline is deterministic enough that a full workflow engine isn't strictly required.

### 2.2 Graph Database

| Option | Fit | Pros | Cons | Cost |
|--------|-----|------|------|------|
| **Neo4j Community** | Current | Already validated in PoC, rich Cypher query language, excellent tooling, large ecosystem | Community Edition lacks clustering/HA, AGPL license (not an issue for SaaS), single-instance only | Free (self-hosted) |
| **Neo4j Aura (managed)** | High | Zero-ops, automatic backups, scaling | Expensive at scale ($65+/mo per DB, and you need one per campaign or a shared instance with tenant isolation) | $65-650+/mo |
| **Neo4j Enterprise** | Future | Clustering, HA, role-based access, performance | Very expensive licensing ($36K+/yr) | $36K+/yr |
| **Amazon Neptune** | Low | Managed, AWS-native | No Cypher (uses Gremlin/SPARQL), weaker for property graph patterns, would require rewriting all queries | $0.10/hr+ |
| **TigerGraph** | Low | Excellent for analytics at massive scale | Overkill, different paradigm, steep learning curve | Enterprise pricing |
| **Memgraph** | Medium | Cypher-compatible, in-memory (fast), open-source | Smaller ecosystem, less mature tooling, in-memory means higher RAM costs | Free (self-hosted) |
| **FalkorDB** | Medium | Redis-based graph, Cypher subset, very fast for simple traversals | Limited Cypher support, less mature, may not support DndMaster's complex query patterns | Free (self-hosted) |

**Recommendation:** Stay on Neo4j. The PoC is validated, Cypher queries are already written, and the ecosystem is unmatched for property graphs. For production:
- **MVP:** Neo4j Community self-hosted on a single server per campaign cluster (or shared instance with namespace isolation). This is fine for 100 campaigns.
- **500+ campaigns:** Evaluate Neo4j Aura for operational simplicity, or self-host Neo4j Community with a campaign-per-database approach behind a connection pool.
- **Tenant isolation:** The PRD specifies "database per campaign" — Neo4j supports multiple databases per instance in Enterprise only. For Community, you need separate instances or a shared database with campaign-scoped queries (simpler, cheaper, adequate for MVP).

**Important:** The PRD's "database per campaign" model creates operational complexity at scale. Reconsider this — a shared graph with campaign_id scoping on every node/relationship is simpler and likely sufficient. The data isolation is logical, not physical. Reserve physical isolation for enterprise/compliance customers later.

### 2.3 Authentication

| Option | Fit | Pros | Cons | Cost |
|--------|-----|------|------|------|
| **Clerk** | High | Excellent DX, React-native, email/social/MFA out of box, invite flows, org support | Vendor lock-in, pricing scales with MAU | Free to 10K MAU, then $0.02/MAU |
| **Auth0** | High | Battle-tested, RBAC, MFA, social login, machine-to-machine tokens | Complex configuration, expensive at scale, Okta acquisition has degraded DX | Free to 25K MAU, then $23/1K MAU |
| **Supabase Auth** | Medium | Free tier generous, Postgres-native, good if using Supabase for other things | Less polished invite/org flows, tied to Supabase ecosystem | Free to 50K MAU |
| **Firebase Auth** | Medium | Free tier very generous, well-documented | Google ecosystem lock-in, no native org/team concept | Free to 50K MAU |
| **Custom (JWT + bcrypt)** | Low | Full control | Time sink for 2 devs on a 3-month timeline, security risk surface, you'll rebuild what Clerk already has | Dev time |

**Recommendation:** **Clerk**. The DndMaster auth model (DM creates account, invites players by email, character assignment, campaign-scoped roles) maps directly to Clerk's organization + invitation model. The DX is excellent for React/Next.js. At DndMaster's scale targets (100-1,500 campaigns, ~5-10 users per campaign = 500-15,000 MAU), Clerk's pricing is manageable ($0-300/mo). Do not build auth — it's the highest-risk, lowest-differentiation component.

### 2.4 Payments

| Option | Fit | Pros | Cons | Cost |
|--------|-----|------|------|------|
| **Stripe** | High | Industry standard, excellent API, subscription + usage-based billing, Stripe Billing handles pro-rating, invoicing, tax | 2.9% + $0.30 per transaction | Transaction fees |
| **Paddle** | Medium | Merchant of record (handles tax/compliance for you), good for SaaS | Less flexible billing models, higher fees (~5%), less control | ~5% + $0.50 |
| **LemonSqueezy** | Low | Simple, MoR, good for indie | Limited billing model flexibility, less mature API | ~5% + $0.50 |

**Recommendation:** **Stripe**. The DndMaster billing model (per-campaign, per-user, DM rate decreases as players join) is custom enough that you need Stripe's flexibility. Stripe Billing can handle the subscription logic. Stripe is the obvious choice — the question is not "should we use Stripe" but "should we use Stripe Billing for subscription management or build subscription logic ourselves on top of Stripe Payments." For MVP, use Stripe Billing with metered/tiered pricing.

### 2.5 Hosting & Infrastructure

| Option | Fit | Pros | Cons | Cost |
|--------|-----|------|------|------|
| **Railway** | High for MVP | Deploy from Git, managed Postgres/Redis, simple scaling, good DX | Less control at scale, no GPU instances | $5-200/mo for MVP |
| **Render** | High for MVP | Similar to Railway, free tier, managed databases | Slightly less polished than Railway | $0-200/mo |
| **Vercel** | Frontend only | Best-in-class Next.js hosting, edge functions | Not for backend services, Python pipeline needs separate hosting | $0-20/mo (frontend) |
| **AWS (ECS/Fargate)** | High for scale | Full control, GPU instances available, mature ecosystem | Complex for 2 devs, significant ops overhead | $200-2,000+/mo |
| **GCP (Cloud Run)** | Medium | Good serverless containers, decent Python support | Smaller ecosystem than AWS, less intuitive | $100-500/mo |
| **Fly.io** | Medium | Edge deployment, good for global, simple container hosting | Smaller company risk, less managed services | $50-300/mo |
| **Self-managed (bare metal)** | Low | Cheapest at high scale | Enormous ops burden for 2 devs | Varies |

**Recommendation:** Split approach:
- **Frontend (marketing + app):** Vercel (if Next.js) or Cloudflare Pages. Zero-ops, excellent performance.
- **Backend API + pipeline:** Railway for MVP. It handles Postgres, Redis, and Python services with minimal ops. When you outgrow it (probably around 500 campaigns), migrate backend to AWS ECS/Fargate.
- **Neo4j:** Self-hosted on a dedicated VM (AWS EC2 or Hetzner for cost) or Neo4j Aura.
- **Avoid** managing Kubernetes at this stage. The ops burden will consume your 3-month timeline.

---

## 3. Production Architecture Patterns for LLM-Heavy Applications

### 3.1 Queue-Based Async Ingestion

The extraction pipeline must be fully async. A session upload should return immediately; extraction happens in the background.

```
Upload → Validate → Queue → Extract (11 lenses) → Merge → DM Review Queue → Publish
```

**Pattern:** Producer-consumer with a persistent job queue.

- **Job queue:** Redis + Bull/BullMQ (Node) or Celery + Redis (Python) or Postgres-backed queue (pg-boss, simple and transactional)
- **Job states:** pending → preprocessing → extracting → merging → review → published (+ failed, retrying)
- **Concurrency:** Process multiple lenses in parallel per session. Rate-limit API calls to stay within Anthropic tier limits.
- **Idempotency:** Every extraction job must be safely retryable. Store intermediate results. Never lose partial progress.
- **Dead letter queue:** Failed jobs after N retries go to DLQ for manual inspection (maps to FR16: alert ops on stuck jobs).

**Key design decision:** Process lenses in parallel or sequentially?
- **Parallel:** Faster (all 11 lenses run simultaneously). Higher burst API cost. Simpler orchestration.
- **Sequential with dependencies:** Some lenses may benefit from earlier lens output (e.g., entity resolution lens runs after NPC lens). Slower but potentially higher quality.
- **Recommended:** Parallel with a merge/reconciliation step. The PoC already runs lenses independently.

### 3.2 Cost Optimization Strategies

| Strategy | Savings Estimate | Complexity | When to Implement |
|----------|-----------------|------------|-------------------|
| **Batch API** | 50% on all non-real-time calls | Low | **Day 1** — extraction is inherently async, batch API is free money |
| **Multi-model routing** | 30-50% vs all-Opus | Low | **Day 1** — already proven in PoC (8 Opus + 3 Sonnet) |
| **Prompt caching** | 10-30% on repeated system prompts | Low | **Day 1** — Anthropic prompt caching reduces cost for shared system prompts across lenses |
| **Progressive enrichment** | 20-40% | Medium | **Month 2** — run 4 core lenses immediately, backfill 7 depth lenses overnight |
| **Result caching** | Variable | Medium | **Month 2** — cache entity page content, inquiry responses for common queries |
| **Lens consolidation** | 15-25% | Medium | **Month 3+** — can any lenses be merged to reduce total API calls? |
| **Fine-tuned small models** | 60-80% per lens migrated | High | **Month 6+** — only after ground truth data accumulates |
| **Semantic deduplication** | 5-15% | Medium | **Month 3+** — detect and skip re-extraction of unchanged content |

**Batch API is the single highest-impact, lowest-effort optimization.** Anthropic's batch API provides 50% cost reduction with a 24-hour SLA. Since extraction is async (user uploads, goes away, comes back later), batch processing is perfectly acceptable. At 1,500 campaigns, this alone saves $40,000-70,000/month.

### 3.3 Multi-Model Routing

Design the pipeline so every lens specifies its model requirement:

| Lens Category | Recommended Model | Rationale |
|---------------|-------------------|-----------|
| **Entity resolution** | Opus | Requires cross-reference reasoning, ambiguity detection |
| **Relationship inference** | Opus | Nuanced — ally vs. servant vs. reluctant ally |
| **DM-secret detection** | Opus | Must catch subtext, unreliable narrator signals |
| **Temporal supersession** | Opus | Reasoning about what replaces what, when |
| **NPC extraction** | Sonnet | Well-defined schema, clear extraction targets |
| **Location extraction** | Sonnet | Hierarchical but structured |
| **Inventory/items** | Sonnet | Highly structured, minimal ambiguity |
| **Timeline events** | Sonnet | Chronological, factual extraction |
| **Lore extraction** | Opus or Sonnet | Depends on complexity — world lore may need Opus |
| **Session recap generation** | Sonnet | Narrative generation, not extraction |
| **Fact trimming/dedup** | Haiku | Utility task, low reasoning requirement |
| **Inquiry (query answering)** | Sonnet | Good quality, fast, cost-effective for real-time |

**Architecture principle:** Model selection should be configurable per lens, not hardcoded. Store it in config so you can A/B test and adjust without code changes.

### 3.4 Caching Architecture

```
                    ┌─────────────┐
User Query ───────→ │ Query Cache  │──hit──→ Return cached
                    └──────┬──────┘
                           │ miss
                    ┌──────▼──────┐
                    │ Retrieval   │ (graph traversal + context assembly)
                    └──────┬──────┘
                    ┌──────▼──────┐
                    │ LLM Call    │
                    └──────┬──────┘
                    ┌──────▼──────┐
                    │ Cache Result │
                    └─────────────┘
```

- **Entity page cache:** Pre-computed at ingestion time (FR45 already requires this). Invalidate on new ingestion or DM edit.
- **Inquiry cache:** Hash the query + campaign state version. Same question on unchanged data = cached answer. Short TTL (invalidate on any new ingestion).
- **Prompt cache:** Anthropic's built-in prompt caching for system prompts shared across lens invocations.

---

## 4. Scaling Considerations: 0 to 1,500 Campaigns

### 4.1 Scale Milestones

| Milestone | Campaigns | Users (est.) | Sessions/mo | Graph Nodes (est.) | Key Pressure Points |
|-----------|-----------|-------------|-------------|--------------------|--------------------|
| **Launch** | 1-10 | 5-60 | 10-20 | 500-5,000 | Everything manual, bugs everywhere |
| **Early traction** | 10-100 | 60-600 | 20-200 | 5K-50K | Ingestion queue depth, Neo4j single-instance limits |
| **Growth** | 100-500 | 600-3,000 | 200-1,000 | 50K-500K | API rate limits, Neo4j memory, job queue throughput |
| **Target** | 500-1,500 | 3,000-9,000 | 1,000-3,000 | 500K-5M | Need horizontal scaling, cost optimization critical |

### 4.2 Component Scaling

| Component | 100 Campaigns | 500 Campaigns | 1,500 Campaigns |
|-----------|--------------|--------------|-----------------|
| **Neo4j** | Single instance, 8GB RAM | Single instance, 32GB RAM, read replicas | Sharded by campaign cohort or Neo4j Aura Pro |
| **API server** | 1-2 instances | 2-4 instances behind LB | 4-8 instances, auto-scaling |
| **Job queue** | Single Redis | Redis with persistence | Redis Cluster or managed (ElastiCache) |
| **Workers** | 2-4 extraction workers | 8-16 workers | 20-40 workers, auto-scaled on queue depth |
| **Postgres** | Single instance (users, billing, jobs) | Read replica | Managed (RDS), read replicas |
| **LLM API** | Standard tier, sequential | Batch API, parallel lenses | Batch API, rate-limit management, consider Tier 4 |

### 4.3 Anthropic API Rate Limits

| Tier | RPM | TPM (Input) | TPM (Output) | Cost to Unlock |
|------|-----|-------------|--------------|----------------|
| Tier 1 | 50 | 40K | 8K | $0 |
| Tier 2 | 1,000 | 80K | 16K | $100 deposit |
| Tier 3 | 2,000 | 160K | 32K | $500 cumulative |
| Tier 4 | 4,000 | 400K | 80K | Custom |

At 500+ campaigns processing concurrently, you'll need Tier 3-4 rate limits. Plan for this early — request limit increases proactively. The batch API has separate (higher) limits.

---

## 5. Data Moat Evaluation

### 5.1 Proprietary Data That Accumulates

| Data Asset | Accumulation Rate | Defensibility | Value |
|-----------|-------------------|---------------|-------|
| **Campaign knowledge graphs** | Every session adds 100-300+ facts | Very high — this is the user's campaign, unique to them | Core product value, switching cost |
| **Canonical name dictionaries** | Grows with each campaign, each session | High — campaign-specific vocabulary is hard to rebuild | Accuracy improvement over time |
| **Entity resolution mappings** | Per campaign, cross-session | High — "the old man" = "Devrone" is learned, not obvious | Quality differentiator |
| **Extraction ground truth** | DM corrections create labeled data | Very high — this is training data for fine-tuning | Competitive moat for model improvement |
| **Cross-campaign patterns** | Aggregate across all campaigns | Medium — common TTRPG patterns, fantasy tropes | Could improve extraction for new campaigns |
| **User behavior data** | Queries, corrections, time-on-page | Medium — informs product and model improvement | Product optimization |

### 5.2 Moat Assessment

**Strong moat — individual campaign level:**
- A campaign with 50+ sessions of structured knowledge, entity resolution, and canonical name mappings is effectively impossible to migrate. The product brief correctly identifies this.
- Switching cost increases linearly with usage — this is a rare and powerful retention mechanic.
- DM corrections create a feedback loop that improves accuracy — the more you use it, the better it gets for your campaign.

**Moderate moat — aggregate level:**
- Cross-campaign extraction patterns (common D&D entities, standard fantasy tropes) create a domain-specific advantage that new entrants would need to rebuild.
- DM corrections across all campaigns create a labeled dataset for fine-tuning — this is the real long-term moat against competitors who would use the same foundation models.

**Weak moat — technology level:**
- The multi-lens extraction architecture is an implementation pattern, not a proprietary technology. A well-funded competitor could replicate it in 3-6 months.
- Neo4j as a graph database is commodity infrastructure.

**Net assessment:** The moat is strong but **data-driven, not technology-driven**. The competitive advantage accrues with scale and usage. Speed to market and user acquisition are what make the moat real — the same architecture without 10,000 campaigns of correction data is much less defensible.

### 5.3 Moat Acceleration Strategy

1. **Invest in the correction feedback loop** — make it trivially easy for DMs to correct facts. Every correction is a labeled training example.
2. **Build the canonical dictionary as a shared resource** — common D&D proper nouns (Forgotten Realms, standard monsters, published module entities) can pre-populate new campaigns, reducing onboarding friction and demonstrating immediate value.
3. **Track extraction accuracy over time** — demonstrate measurable improvement as a marketing asset ("DndMaster's extraction accuracy improves 2% per month as our community teaches the AI").

---

## 6. Multi-Provider LLM Strategy

### 6.1 Provider Landscape (March 2026)

| Provider | Frontier Model | Strengths | Weaknesses | API Maturity |
|----------|---------------|-----------|------------|-------------|
| **Anthropic (Claude)** | Opus 4, Sonnet 4 | Best for structured extraction, strong instruction following, batch API | Smaller model lineup, no fine-tuning API yet | Excellent |
| **OpenAI** | GPT-4.5, o3 | Broad model range, fine-tuning available, massive scale | Structured extraction quality slightly below Claude for complex tasks, pricing competitive but not cheaper | Excellent |
| **Google (Gemini)** | Gemini 2.5 Pro | Long context (1M+), good at document understanding, competitive pricing | Less consistent on structured output, API less polished | Good |
| **Mistral** | Mistral Large 2 | EU-based (GDPR), competitive pricing, good open-weight options | Smaller model than frontier, less capable on complex reasoning | Good |
| **DeepSeek** | DeepSeek-V3 | Very cost-effective, strong reasoning | China-based (data sovereignty concerns), API availability less reliable | Moderate |

### 6.2 Recommended Multi-Provider Strategy

**Primary: Anthropic (Claude)**
- All extraction lenses, inquiry, recap generation
- Batch API for cost optimization
- Rationale: Already validated in PoC, best extraction quality, excellent API

**Fallback 1: OpenAI (GPT-4.5 / o3)**
- Drop-in replacement for extraction if Anthropic has outages or pricing changes
- Fine-tuning available — could fine-tune GPT-4o-mini as a cost-effective lens replacement
- Rationale: Most mature API, broadest model selection, fine-tuning option

**Fallback 2: Google (Gemini 2.5 Pro)**
- Long-context advantage for processing very long transcripts (4-hour sessions can exceed 128K tokens)
- Competitive pricing for high-volume extraction
- Rationale: 1M+ context window is uniquely valuable for long transcripts

**Utility/Cost tier: Groq or Together.ai (open models)**
- Haiku-replacement tasks: fact trimming, deduplication, simple classification
- Rationale: 5-10x cheaper than Claude Haiku for utility tasks

### 6.3 Abstraction Layer

Build a thin model abstraction from day one:

```python
class LLMClient:
    def extract(self, prompt, schema, model_config) -> StructuredOutput:
        provider = model_config.provider  # "anthropic", "openai", "google"
        model = model_config.model        # "opus-4", "gpt-4.5", "gemini-2.5-pro"
        # Route to appropriate provider SDK
```

**Do not use LangChain's LLM abstraction** — it adds complexity without sufficient value for this use case. A thin wrapper (50-100 lines) over each provider's SDK is cleaner and more debuggable. You need:
- Unified structured output parsing (each provider handles JSON mode differently)
- Unified error handling and retry logic
- Unified token counting and cost tracking
- Provider-specific optimizations (Anthropic batch API, OpenAI fine-tuning, Gemini long context)

---

## 7. Infrastructure Cost Modeling

### 7.1 Assumptions

- Average 2 sessions/month per campaign
- Average 1.5-2M tokens per session (current PoC baseline)
- 5 users per campaign (1 DM + 4 players)
- 10 inquiry queries per user per month
- Using batch API for extraction (50% discount)

### 7.2 Cost Model

| Cost Category | 100 Campaigns | 500 Campaigns | 1,500 Campaigns |
|---------------|--------------|--------------|-----------------|
| **LLM — Extraction** | | | |
| Opus lenses (batch) | $1,200-2,000/mo | $6,000-10,000/mo | $18,000-30,000/mo |
| Sonnet lenses (batch) | $150-250/mo | $750-1,250/mo | $2,250-3,750/mo |
| Haiku utility (batch) | $25-50/mo | $125-250/mo | $375-750/mo |
| **LLM — Inquiry** | | | |
| Sonnet for queries | $300-500/mo | $1,500-2,500/mo | $4,500-7,500/mo |
| **Infrastructure** | | | |
| Hosting (compute) | $200-400/mo | $500-1,000/mo | $1,500-3,000/mo |
| Neo4j (self-hosted) | $100-200/mo | $300-600/mo | $800-1,500/mo |
| Postgres (managed) | $50-100/mo | $100-200/mo | $200-400/mo |
| Redis | $30-50/mo | $50-100/mo | $100-200/mo |
| **Third-Party Services** | | | |
| Clerk (auth) | $0-50/mo | $50-200/mo | $200-500/mo |
| Stripe fees (2.9%) | ~$150-400/mo | ~$750-2,000/mo | ~$2,250-6,000/mo |
| Email (SendGrid/Postmark) | $0-20/mo | $20-50/mo | $50-100/mo |
| Monitoring (Datadog/etc) | $0-100/mo | $100-300/mo | $300-500/mo |
| STT (if applicable) | $100-400/mo | $500-2,000/mo | $1,500-6,000/mo |
| **Total** | **$2,300-4,500/mo** | **$10,750-20,450/mo** | **$31,025-60,200/mo** |

### 7.3 Revenue vs Cost

| Scale | Est. Revenue | Est. Cost | Gross Margin |
|-------|-------------|-----------|-------------|
| 100 campaigns (500 users) | $3,500-5,000/mo | $2,300-4,500/mo | 10-52% |
| 500 campaigns (2,500 users) | $17,500-25,000/mo | $10,750-20,450/mo | 18-53% |
| 1,500 campaigns (7,500 users) | $52,500-75,000/mo | $31,025-60,200/mo | 20-53% |

**Revenue assumptions:** $20/mo DM + avg 2 players at $7.50/mo = $35/mo per campaign base. With table discount adjustments, ~$25-40/mo effective per campaign.

**Key insight:** Unit economics are tight but viable. Gross margin improves modestly with scale (infrastructure costs have some fixed component) but LLM costs scale nearly linearly. **The path to healthy margins is cost optimization (batch API, model routing, progressive enrichment), not just revenue growth.** A 50% reduction in Opus usage (via Sonnet migration for simpler lenses or progressive enrichment) would add 10-15 points of gross margin.

### 7.4 Break-Even Analysis

With 2 founders taking modest salaries ($80K-100K each = $13K-17K/mo combined):

| Fixed Costs | Monthly |
|------------|---------|
| Founder salaries | $13,000-17,000 |
| Office/misc | $500-1,000 |
| **Total fixed** | **$13,500-18,000** |

Break-even (covering fixed + variable costs) requires approximately **300-500 campaigns** depending on pricing optimization and cost management. This is achievable within the 6-month target.

---

## 8. Technical Debt Risks of Shipping Fast (3-Month Timeline)

### 8.1 High-Risk Technical Debt

| Debt Category | What Happens | Impact | Mitigation |
|--------------|-------------|--------|------------|
| **No extraction test suite** | Lens changes break quality silently | Users see worse results, can't detect regression | Build golden test set from PoC data — 50 transcript excerpts with expected extractions. Run on every lens change. |
| **Hardcoded model routing** | Can't A/B test models, can't respond to pricing changes | Locked into cost structure, slow to optimize | Config-driven model selection from day 1. 2 hours of work saves months later. |
| **No cost tracking per session** | Can't calculate unit economics, can't bill accurately | Flying blind on margins | Log tokens in/out per lens per session. Build a cost dashboard early. |
| **Monolithic extraction pipeline** | Can't scale lenses independently, one failure blocks all | Reliability issues, can't optimize individual lenses | Each lens should be an independent worker that can be deployed/scaled/retried independently. |
| **No migration strategy for Neo4j schema** | Schema changes require manual data migration | Downtime, data loss risk, afraid to evolve schema | Version the graph schema. Build migration scripts from the start. |
| **Skipping tenant isolation testing** | Campaign A's data leaks into Campaign B's results | Security/trust disaster, potential legal liability | Automated tests that verify cross-campaign isolation on every deploy. |

### 8.2 Medium-Risk Technical Debt

| Debt Category | What Happens | Impact | Mitigation |
|--------------|-------------|--------|------------|
| **No observability** | Can't diagnose production issues | Slow incident response, frustrated users | Basic structured logging + error tracking (Sentry) from day 1. Add metrics later. |
| **Sync extraction (no queue)** | Upload blocks until extraction completes | Terrible UX, timeouts on large uploads | Async queue from day 1 — this is architectural, not debt. |
| **No rate limiting on inquiry** | A single user burns through LLM budget | Cost spike, potential service degradation | Basic per-user rate limits on inquiry endpoint. |
| **Skipping CI/CD** | Manual deploys, fear of shipping | Slower iteration, more bugs in production | GitHub Actions + Railway auto-deploy. 1-2 hours to set up. |
| **No rollback mechanism** | Bad extraction can't be undone | DM loses trust, support burden | Extraction results stored with version. Rollback = restore previous version. |
| **Tightly coupled frontend-backend** | Can't iterate on UI without backend changes | Slower development velocity | API-first design. Define contracts early. |

### 8.3 Acceptable Debt for MVP (Ship It)

These are fine to defer:

| Item | Why It's OK to Defer |
|------|---------------------|
| Horizontal scaling | 100 campaigns doesn't need it |
| Multi-region deployment | All early users will be US-based |
| Advanced caching | Premature optimization |
| Load testing | Real traffic will be the test |
| Automated DR/backup testing | Manual backups are fine for MVP |
| Performance optimization | Make it work, then make it fast |
| Advanced monitoring/alerting | Basic error tracking is sufficient |
| Internationalization | English-only is fine for launch |
| Accessibility (beyond basics) | Important but can iterate post-launch |

### 8.4 The 3-Month Reality Check

With 2 experienced devs and a 3-month timeline, the biggest risk is not technical debt — it's **scope**. The PRD has 137 FRs across 18 capability areas. A realistic MVP for 3 months:

**Must ship (Month 1-2):**
- Upload artifacts (web upload, not capture plugins)
- Extraction pipeline (production queue, not Claude Code agents)
- Knowledge base (Neo4j, entity pages, basic browsing)
- Inquiry (natural language Q&A with citations)
- Session recaps
- DM review workflow (canonical names, fact approval)
- Auth (Clerk) + basic campaign/user management
- Basic billing (Stripe, single plan)

**Should ship (Month 3):**
- DM-secret visibility filtering
- Player invite flow + character-scoped access
- Discord bot capture
- Notifications (email)
- Admin dashboard (basic)
- Marketing site (landing page)

**Defer to post-launch:**
- Google Meet extension
- Bulk backfill optimization
- Advanced billing (table discounts, plan changes)
- Advanced entity management (merge, split)
- File security (malware scanning, magic byte validation)
- MFA
- Mobile optimization
- All "visual campaign experience" features

**The capture plugins (Discord bot, Google Meet extension) are the highest-risk items in the MVP scope.** They depend on third-party platform APIs, require real-time audio handling, and add significant complexity. Consider launching with upload-only and adding capture plugins as a fast follow — this lets you validate the core value proposition (extraction + knowledge base) without the capture complexity.

---

## Summary: What the Strategy Advisor and Technical Architect Must Know

### Strategic Imperatives

1. **Claude API + batch is the right call for MVP.** Self-hosting is a distraction. Batch API alone cuts extraction costs 50%.
2. **Unit economics are viable but tight.** Gross margins of 20-50% depending on optimization. The #1 lever is reducing Opus usage through multi-model routing and progressive enrichment.
3. **The moat is data, not technology.** Speed to market and user acquisition determine whether the moat becomes real. Every DM correction is a labeled training example.
4. **Scope is the biggest risk.** 137 FRs in 3 months with 2 devs requires aggressive prioritization. Cut capture plugins from MVP if necessary.
5. **Build the abstraction layers from day 1.** Config-driven model selection, cost tracking per session, tenant isolation testing. These take hours now and save months later.

### Key Technical Decisions

| Decision | Recommendation | Confidence |
|----------|---------------|------------|
| LLM provider | Anthropic primary, OpenAI fallback, abstraction layer | High |
| Extraction orchestration | LangGraph or custom Python + task queue | Medium — depends on team preference |
| Graph DB | Neo4j (stay with what's validated) | High |
| Auth | Clerk | High |
| Payments | Stripe | High |
| Frontend hosting | Vercel (if Next.js) | High |
| Backend hosting | Railway for MVP, AWS for scale | High |
| Tenant model | Shared graph with campaign scoping (not DB-per-campaign) | Medium — reconsider PRD's DB-per-campaign |
| Extraction processing | Async queue + parallel lenses + batch API | High |

### Numbers to Remember

- Per-session extraction cost: ~$14-23 (batch API)
- Break-even: ~300-500 campaigns
- 1,500 campaigns infrastructure: ~$31-60K/mo
- 1,500 campaigns revenue: ~$52-75K/mo
- Batch API saves 50% on extraction — implement day 1
- Opus produces 1.7-2.6x more facts than Sonnet — quality matters, don't downgrade blindly
