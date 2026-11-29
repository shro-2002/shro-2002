<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/hero-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Shroddha Ghosh, Software Engineer. AI systems, agentic AI, LLM evaluation, and backend engineering." src="assets/hero-light.svg" width="100%">
</picture>

I build tool-using AI systems and the backend controls that make their actions auditable. My portfolio focuses on payments and commerce, where a proposed refund, dispute filing, or order needs verifiable evidence and explicit authorization. At GE Vernova, I work on Python and SQL backend services and data pipelines as a Software Engineering Specialist.

[Selected work](#selected-work) · [Contact](#contact)

## Merged upstream in AgentTune

While auditing SQL rewards, I found that AgentTune 1.1.5 rejected equivalent results with reordered columns and scored every Tiny Aya rollout −1 when tool results were folded into user turns. My column-order fix shipped in **AgentTune 1.1.7**. Maintainers hardened the matcher and replaced my workaround for folded tool turns after finding a forgery my tests missed.

[Bug report](https://github.com/Lexsi-Labs/AgentTune/issues/20) · [Merged PR #21](https://github.com/Lexsi-Labs/AgentTune/pull/21) · [Maintainer PR #22](https://github.com/Lexsi-Labs/AgentTune/pull/22) · [Release verification](https://github.com/shro-2002/rewardshield/blob/main/reports/upstream/OUTCOME.md)

## Selected work

### RewardShield · LLM evaluation research

Tests SQL reward quality for fine-tuning. The preregistered study scored 1,360 Tiny Aya rollouts against a rebuilt Spider suite. In an exploratory 200-reseed analysis, targeted four-database checks lowered false-accept share by **1.57 percentage points** versus random four-database checks on held-out schemas. Single-seed LoRA accuracy was **inconclusive** (−1.06 points, 95% CI spans zero).

[Repository](https://github.com/shro-2002/rewardshield) · [Preregistration](https://github.com/shro-2002/rewardshield/blob/main/HYPOTHESES.md) · [Results and audit](https://github.com/shro-2002/rewardshield/blob/main/RESULTS.md)

### PayOps Sentinel · PayPal sandbox

Investigates refund spikes. A read-only agent proposes drivers, the server retests them, and refunds require action-bound human approval. On 360 held-out synthetic runs, the deterministic checker cut false attribution from **26.9% to 2.8%** versus a share-of-excess baseline, with 9.3% wrongful abstention. Live-model evaluation ran seven cases per protocol.

[Repository](https://github.com/shro-2002/payops-sentinel) · [Evaluation](https://github.com/shro-2002/payops-sentinel/blob/main/docs/EVALUATION.md) · [Security model](https://github.com/shro-2002/payops-sentinel/blob/main/docs/SECURITY_MODEL.md)

### AgentDoor · Live MCP demo

Lets a bakery rehearse ordering rules for people and AI agents. Claude drafts policy for owner approval. Deterministic checkout uses Ed25519-signed quotes and atomic MySQL capacity reservations. The illustrative shop recorded **zero units oversold in 50 simulated orders** and accepts no payments.

[Repository](https://github.com/shro-2002/agentdoor) · [Architecture](https://github.com/shro-2002/agentdoor/blob/main/planning/03_ARCHITECTURE.md) · [Live demo](https://agentdoor.shop)

### Engineering Lab · Live portfolio monitoring

Tracks CI, deployments, and dependency advisories across **17 public repositories**. Separate GitHub Actions jobs run regression tests for six allowlisted Python repos and write observations. Each daily run sends three HTTPS probes per eligible deployment from one runner region, about two seconds apart. Outages between runs can go unseen. Automated maintenance PRs are disabled.

[Repository](https://github.com/shro-2002/engineering-lab) · [Dashboard](https://shro-2002.github.io/engineering-lab/) · [Daily observations](https://github.com/shro-2002/engineering-lab/tree/main/observations)

### DisputeDesk · Mock payment gateway

Coordinates synthetic chargebacks in team chat. Code checks evidence eligibility and requires FinOps lead approval above the filing limit. The mock gateway verifies an HMAC audit chain and consumes single-use approvals. A documented run passed **349 tests**, including 99 gate cases. The chain trusts the HMAC key holder.

[Repository](https://github.com/shro-2002/disputedesk) · [Claim audit](https://github.com/shro-2002/disputedesk/blob/main/docs/README_CLAIM_AUDIT.md) · [Approval tests](https://github.com/shro-2002/disputedesk/blob/main/tests/test_gate_attacks.py)

## Engineering capabilities and stack

- **Agentic systems** — MCP SDK over Streamable HTTP and the Claude API. Typed tool calls, read-only investigation, and explicit authorization for actions.
- **Evaluation and reproducibility** — TRL and PEFT for LoRA fine-tuning. Preregistered hypotheses, held-out comparisons, bootstrap intervals, and replayable evidence. I report abstentions, sensitivity to seeds, and inconclusive results.
- **Backend reliability and security** — Python with FastAPI, TypeScript with Express, PostgreSQL, and MySQL. Transactions, idempotent execution, signed quotes, and tests for replay, authorization, and concurrent writes.
- **Testing and operations** — pytest and Vitest suites, with GitHub Actions for CI and scheduled checks.

## Supporting work

- **Evidence and evaluation** — [Half-Life](https://github.com/shro-2002/halflife) ranks claims for rechecking, with no measurable lift from decay-based ranking. [AuditGlimmer](https://github.com/shro-2002/auditglimmer) extracts evidence from collateral photos. In its historical study, it read 11/16 serials correctly, below target, and auto-verified one disputed reading. [Metric Mirage](https://github.com/shro-2002/metric-mirage) separates group-mix effects.
- **Decision support and controls** — [AcceptGuard](https://github.com/shro-2002/acceptguard) reviews MSME payment deadlines (synthetic evaluation), [Countersign](https://github.com/shro-2002/countersign) checks refund authorization (PayPal sandbox), [KinSync](https://github.com/shro-2002/KinSync) handles care handoffs (simulated Alexa+), and [AmanShift](https://github.com/shro-2002/amanshift) supports heat-risk planning.

## Current focus

I’m focused on testing agent workflows where evidence is incomplete or permissions change, with particular interest in when to abstain, require approval, or retry safely.

I use AI coding assistants for much of the portfolio implementation. I own the scope, architecture, code review, evaluations, and release decisions.

<details>
<summary>Generated GitHub activity</summary>

<!-- activity:start -->
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/activity/activity-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/activity/activity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/activity-dark.svg">
  <img alt="Weekly public GitHub contributions for the last 8 complete weeks, Oct 4 – Nov 28, 2026 (Oct 4: 0, Oct 11: 10, Oct 18: 56, Oct 25: 65, Nov 1: 17, Nov 8: 71, Nov 15: 135, Nov 22: 50). These weeks hold 404 of the 406 public contributions in the last 12 months. 9 pull requests merged in 12 months, 1 upstream. Data as of 2026-11-29." src="assets/activity/activity-light.svg" width="100%">
</picture>

**Recently shipping**

- **2026-11-15 · Upstream PR merged** · [Lexsi-Labs/AgentTune\#21](https://github.com/Lexsi-Labs/AgentTune/pull/21): fix: result\_match\_reward reads folded tool results and accepts reordered columns
- **2026-11-28 · Commit** · [engineering-lab](https://github.com/shro-2002/engineering-lab/commit/f92f07c71d866a6ee4d54b18c825069c8f3c13ec): data(observations): daily measurements 2026-11-29
- **2026-11-21 · Commit** · [acceptguard](https://github.com/shro-2002/acceptguard/commit/e93e4f5c122c43559cdad5f33d240d9a8681ea51): fix(verify): drop the quoted-region exemption from the medium check
- **2026-11-20 · Commit** · [agentdoor](https://github.com/shro-2002/agentdoor/commit/7c4797fa1d256290d608bf00a352d3b32890a4b9): fix: release hardening from the final submission audit

The chart covers Oct 4 – Nov 28, 2026 only; those weeks hold 404 of my 406 public contributions in the last 12 months, and GitHub's own graph under this README shows the full year. Rebuilt daily by the [activity workflow](.github/workflows/activity.yml) from public GitHub data; pull requests to this profile repository, housekeeping commits and bot commits are left out. Data as of 2026-11-29.
<!-- activity:end -->

</details>

## Contact

[Portfolio](https://shroddha-portfolio.vercel.app) · [LinkedIn](https://www.linkedin.com/in/shroddha-ghosh-90b332232/)
