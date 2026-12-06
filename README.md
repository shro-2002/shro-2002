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

<h3><a href="https://github.com/shro-2002/rewardshield"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/cards/rewardshield-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/cards/rewardshield-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/rewardshield-dark.svg">
  <img src="assets/cards/rewardshield-light.svg" width="100%" alt="RewardShield · LLM evaluation research">
</picture></a></h3>

Tests SQL reward quality for fine-tuning. The preregistered study scored 1,360 Tiny Aya rollouts against a rebuilt Spider suite. In an exploratory 200-reseed analysis, targeted four-database checks lowered false-accept share by **1.57 percentage points** versus random four-database checks on held-out schemas. Single-seed LoRA accuracy was **inconclusive** (−1.06 points, 95% CI spans zero).

[Repository](https://github.com/shro-2002/rewardshield) · [Preregistration](https://github.com/shro-2002/rewardshield/blob/main/HYPOTHESES.md) · [Results and audit](https://github.com/shro-2002/rewardshield/blob/main/RESULTS.md)

[![rewardshield stars](https://img.shields.io/github/stars/shro-2002/rewardshield?style=flat&label=stars&color=365b68)](https://github.com/shro-2002/rewardshield) [![rewardshield forks](https://img.shields.io/github/forks/shro-2002/rewardshield?style=flat&label=forks&color=365b68)](https://github.com/shro-2002/rewardshield/forks)

<h3><a href="https://github.com/shro-2002/payops-sentinel"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/cards/payops-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/cards/payops-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/payops-dark.svg">
  <img src="assets/cards/payops-light.svg" width="100%" alt="PayOps Sentinel · PayPal sandbox">
</picture></a></h3>

Investigates refund spikes. A read-only agent proposes drivers, the server retests them, and refunds require action-bound human approval. On 360 held-out synthetic runs, the deterministic checker cut false attribution from **26.9% to 2.8%** versus a share-of-excess baseline, with 9.3% wrongful abstention. Live-model evaluation ran seven cases per protocol.

[Repository](https://github.com/shro-2002/payops-sentinel) · [Evaluation](https://github.com/shro-2002/payops-sentinel/blob/main/docs/EVALUATION.md) · [Security model](https://github.com/shro-2002/payops-sentinel/blob/main/docs/SECURITY_MODEL.md) · <a href="https://youtu.be/5SXoGS8ZJnE"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> Demo video</a>

[![payops-sentinel stars](https://img.shields.io/github/stars/shro-2002/payops-sentinel?style=flat&label=stars&color=365b68)](https://github.com/shro-2002/payops-sentinel) [![payops-sentinel forks](https://img.shields.io/github/forks/shro-2002/payops-sentinel?style=flat&label=forks&color=365b68)](https://github.com/shro-2002/payops-sentinel/forks)

<h3><a href="https://github.com/shro-2002/agentdoor"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/cards/agentdoor-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/cards/agentdoor-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/agentdoor-dark.svg">
  <img src="assets/cards/agentdoor-light.svg" width="100%" alt="AgentDoor · Live MCP demo">
</picture></a></h3>

Lets a bakery rehearse ordering rules for people and AI agents. Claude drafts policy for owner approval. Deterministic checkout uses Ed25519-signed quotes and atomic MySQL capacity reservations. The illustrative shop recorded **zero units oversold in 50 simulated orders** and accepts no payments.

[Repository](https://github.com/shro-2002/agentdoor) · [Architecture](https://github.com/shro-2002/agentdoor/blob/main/planning/03_ARCHITECTURE.md) · [Live demo](https://agentdoor.shop) · <a href="https://youtu.be/ES2aL0BVhkI"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> Demo video</a>

[![agentdoor stars](https://img.shields.io/github/stars/shro-2002/agentdoor?style=flat&label=stars&color=365b68)](https://github.com/shro-2002/agentdoor) [![agentdoor forks](https://img.shields.io/github/forks/shro-2002/agentdoor?style=flat&label=forks&color=365b68)](https://github.com/shro-2002/agentdoor/forks)

<h3><a href="https://github.com/shro-2002/engineering-lab"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/cards/engineering-lab-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/cards/engineering-lab-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/engineering-lab-dark.svg">
  <img src="assets/cards/engineering-lab-light.svg" width="100%" alt="Engineering Lab · Live portfolio monitoring">
</picture></a></h3>

Tracks CI, deployments, and dependency advisories across **17 public repositories**. Separate GitHub Actions jobs run regression tests for six allowlisted Python repos and write observations. Each daily run sends three HTTPS probes per eligible deployment from one runner region, about two seconds apart. Outages between runs can go unseen. Automated maintenance PRs are disabled.

[Repository](https://github.com/shro-2002/engineering-lab) · [Dashboard](https://shro-2002.github.io/engineering-lab/) · [Daily observations](https://github.com/shro-2002/engineering-lab/tree/main/observations)

[![engineering-lab stars](https://img.shields.io/github/stars/shro-2002/engineering-lab?style=flat&label=stars&color=365b68)](https://github.com/shro-2002/engineering-lab) [![engineering-lab forks](https://img.shields.io/github/forks/shro-2002/engineering-lab?style=flat&label=forks&color=365b68)](https://github.com/shro-2002/engineering-lab/forks)

<h3><a href="https://github.com/shro-2002/disputedesk"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/cards/disputedesk-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/cards/disputedesk-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/disputedesk-dark.svg">
  <img src="assets/cards/disputedesk-light.svg" width="100%" alt="DisputeDesk · Mock payment gateway">
</picture></a></h3>

Coordinates synthetic chargebacks in team chat. Code checks evidence eligibility and requires FinOps lead approval above the filing limit. The mock gateway verifies an HMAC audit chain and consumes single-use approvals. A documented run passed **349 tests**, including 99 gate cases. The chain trusts the HMAC key holder.

[Repository](https://github.com/shro-2002/disputedesk) · [Claim audit](https://github.com/shro-2002/disputedesk/blob/main/docs/README_CLAIM_AUDIT.md) · [Approval tests](https://github.com/shro-2002/disputedesk/blob/main/tests/test_gate_attacks.py) · <a href="https://youtu.be/A_EF8L1ivME"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> Demo video</a>

[![disputedesk stars](https://img.shields.io/github/stars/shro-2002/disputedesk?style=flat&label=stars&color=365b68)](https://github.com/shro-2002/disputedesk) [![disputedesk forks](https://img.shields.io/github/forks/shro-2002/disputedesk?style=flat&label=forks&color=365b68)](https://github.com/shro-2002/disputedesk/forks)

## Technology stack

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/stack-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/stack-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="AI/ML: PyTorch and NumPy. Backend: Python and FastAPI. Data engineering: PostgreSQL and MySQL. Infrastructure: Docker and GitHub Actions. AI tools: GitHub Copilot, Claude CLI, and Claude Code.">
</picture>

## Engineering highlights

- **Evaluation** — preregistered comparisons, held-out schemas, and bootstrap intervals for LoRA experiments with TRL and PEFT.
- **Authorization** — read-only investigation tools, action-bound approvals, and single-use execution records.
- **Reliability** — database constraints and concurrency tests cover retries, replayed approvals, and competing orders.

## Supporting work

- **Evidence and evaluation** — [Half-Life](https://github.com/shro-2002/halflife) ranks claims for rechecking, with no measurable lift from decay-based ranking. <a href="https://youtu.be/0BJx83UlPSU"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> Half-Life demo</a>. [AuditGlimmer](https://github.com/shro-2002/auditglimmer) extracts evidence from collateral photos. In its historical study, it read 11/16 serials correctly, below target, and auto-verified one disputed reading. <a href="https://youtu.be/xvGoop1LOUE"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> AuditGlimmer demo</a>. [Metric Mirage](https://github.com/shro-2002/metric-mirage) separates group-mix effects.
- **Decision support and controls** — [AcceptGuard](https://github.com/shro-2002/acceptguard) reviews MSME payment deadlines (synthetic evaluation), [Countersign](https://github.com/shro-2002/countersign) checks refund authorization (PayPal sandbox), [KinSync](https://github.com/shro-2002/KinSync) handles care handoffs (simulated Alexa+), and [AmanShift](https://github.com/shro-2002/amanshift) supports heat-risk planning.

## Current focus

I’m focused on testing agent workflows where evidence is incomplete or permissions change, with particular interest in when to abstain, require approval, or retry safely.

I use AI coding assistants for much of the portfolio implementation. I own the scope, architecture, code review, evaluations, and release decisions.

## Engineering activity

GitHub attributes Engineering Lab’s scheduled observation commits to my account. The activity feed and calendar include those automated updates.

<!-- activity:start -->
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/activity/activity-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/activity/activity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/activity-dark.svg">
  <img alt="Weekly public GitHub contributions for the last 8 complete weeks, Oct 11 – Dec 5, 2026 (Oct 11: 10, Oct 18: 56, Oct 25: 65, Nov 1: 17, Nov 8: 71, Nov 15: 135, Nov 22: 112, Nov 29: 122). These weeks hold 588 of the 591 public contributions in the last 12 months. 9 pull requests merged in 12 months, 1 upstream. Data as of 2026-12-06." src="assets/activity/activity-light.svg" width="100%">
</picture>

**Recently shipping**

- **2026-11-15 · Upstream PR merged** · [Lexsi-Labs/AgentTune\#21](https://github.com/Lexsi-Labs/AgentTune/pull/21): fix: result\_match\_reward reads folded tool results and accepts reordered columns
- **2026-12-06 · Commit** · [engineering-lab](https://github.com/shro-2002/engineering-lab/commit/80d9dcd0df5d21fe4371e9fc8fbbe1b7da090c78): data(observations): daily measurements and health report 2026-12-06
- **2026-12-05 · Commit** · [switchsight-visual-task-factory](https://github.com/shro-2002/switchsight-visual-task-factory/commit/68007cb72c3eb975b9d2f9db59510053e28e9ee5): Initial public release of SwitchSight
- **2026-12-04 · Commit** · [kaggle-engineering-portfolio](https://github.com/shro-2002/kaggle-engineering-portfolio/commit/189f4088f66ee52b1e1a5432ddd39bf8e4098104): Kaggle Notebook \| When Knowledge Expires: Time-Aware RAG \| Version 12

The chart covers Oct 11 – Dec 5, 2026 only; those weeks hold 588 of my 591 public contributions in the last 12 months, and GitHub's own graph under this README shows the full year. Rebuilt daily by the [activity workflow](.github/workflows/activity.yml) from public GitHub data; pull requests to this profile repository, housekeeping commits and bot commits are left out. Data as of 2026-12-06.
<!-- activity:end -->

## GitHub statistics

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/stats/profile-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/stats/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats/profile-dark.svg">
  <img src="assets/stats/profile-light.svg" width="100%" alt="Public repositories, followers, total stars, contributions, calendar streaks, top languages and daily contribution graph. Open the linked statistics graphic for values.">
</picture>

¹ Contributions cover the 365 days shown. Streaks count consecutive active calendar days since account creation, allowing today to finish. Stars cover owned public repositories. Language shares measure code bytes in owned public non-forks. [Statistics graphic](assets/stats/profile-light.svg) · [Daily refresh](.github/workflows/profile-statistics.yml)

### Contribution snake

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/shro-2002/shro-2002/contribution-snake/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/shro-2002/shro-2002/contribution-snake/snake-light.svg" width="100%" alt="Animated snake tracing the GitHub contribution calendar">
</picture>

![Approximate profile views](https://komarev.com/ghpvc/?username=shro-2002&label=Approximate+profile+views&color=365b68&style=flat)

The counter estimates profile views from image loads. Repeat loads and caching affect the count.

## Contact

<a href="https://shroddha-portfolio.vercel.app"><img src="assets/icons/portfolio.svg" width="20" height="20" align="absmiddle" alt=""> Portfolio</a> &nbsp; <a href="https://www.linkedin.com/in/shroddha-ghosh-90b332232/"><img src="assets/icons/linkedin.svg" width="20" height="20" align="absmiddle" alt=""> LinkedIn</a> &nbsp; <a href="https://www.youtube.com/@ShroBuilds"><img src="assets/icons/youtube.svg" width="18" height="18" align="absmiddle" alt=""> YouTube</a> &nbsp; <a href="https://huggingface.co/shro-2002"><img src="assets/icons/huggingface.svg" width="18" height="18" align="absmiddle" alt=""> Hugging Face</a> &nbsp; <a href="https://x.com/shrobuilds"><img src="assets/icons/x.svg" width="18" height="18" align="absmiddle" alt=""> X</a>
