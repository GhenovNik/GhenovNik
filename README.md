<!--
  Профиль GitHub: @GhenovNik
  Баннер — два SVG в assets/ (dark.svg + light.svg), GitHub подставит нужный по теме.
  ГДЕ МЕНЯТЬ ТЕКСТ БАННЕРА: генератор gen_banner_v3.py (роли, boot-лог, скиллы,
  контакты) — правишь данные в шапке скрипта и перегенерируешь оба SVG.
-->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/dark.svg?v=5">
    <source media="(prefers-color-scheme: light)" srcset="./assets/light.svg?v=5">
    <img alt="Nicolai Ghenov — AI Engineer (Agentic Systems)" src="./assets/dark.svg?v=5" width="100%">
  </picture>
</p>

---

## 👋 About

AI engineer specializing in agentic systems: multi-agent orchestration, guardrails, evaluation, and human-in-the-loop automation — built and operated end to end.

- 🎯 **Focus:** Dev Harness — a pipeline where AI agents write the code and nothing ships on an agent's word
- 🎓 **Education:** Law degree → fullstack program (2 CRM products) → AI
- 📍 **Based in:** Wilsonville, OR · open to Remote US
- ✉️ **Email:** [nickg.rundev@gmail.com](mailto:nickg.rundev@gmail.com)
- 💼 **LinkedIn:** [in/nick-ghenov](https://www.linkedin.com/in/nick-ghenov)

---

## 🛠️ Tech Stack

**AI / Agents**
![Multi-Agent Systems](https://img.shields.io/badge/Multi--Agent_Systems-D97757?style=flat)
![Guardrails](https://img.shields.io/badge/Guardrails-412991?style=flat)
![MCP](https://img.shields.io/badge/MCP-D97757?style=flat)
![RAG](https://img.shields.io/badge/Hybrid_RAG-10B981?style=flat)
![LLM Evaluation](https://img.shields.io/badge/LLM_Evaluation-7C3AED?style=flat)

**Languages**
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)

**Frontend**
![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat&logo=nextdotjs&logoColor=white)
![Redux Toolkit](https://img.shields.io/badge/Redux_Toolkit-764ABC?style=flat&logo=redux&logoColor=white)
![D3.js](https://img.shields.io/badge/D3.js-F9A03C?style=flat&logo=d3dotjs&logoColor=white)
![Tailwind](https://img.shields.io/badge/Tailwind-06B6D4?style=flat&logo=tailwindcss&logoColor=white)

**Infra / QA**
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat&logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat&logo=playwright&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)

---

## What I'm working on

**Dev Harness — a development pipeline where AI agents write the code and nothing ships on an agent's word** *(private, access on request)*
Coding agents from several vendors plan, implement, and review changes to my projects. A team-lead agent writes a testable spec, a different model implements it, an independent reviewer issues a verdict on the exact commit, and merge and rollout happen only behind machine-checked gates with rollback. Process rules are enforced by command hooks in code, not by prompts. 1,800+ engineering tasks tracked across my projects.

**Agency 007 — multi-agent orchestration platform** *(private, access on request)*
A Telegram-operated AI engineering team: 7 worker roles, modular skills, custom MCP servers, a human-in-the-loop safety kernel, and hybrid RAG guarded by a gold-set evaluation gate.

**Trade Agent AI — trading system with a human-controlled decision path** *(private, access on request)*
US equities, connected to a real brokerage account and run paper-first. A deterministic engine owns every order; AI does the research and never touches the money.

**PreFlight — a pre-flight check for data migrations** *(MVP, private, access on request)*
Compares two accounting exports, before and after a migration, and reports the record-level differences that the totals do not show. One rule for AI: the model proposes, code verifies, a human confirms. Ships with an evaluation harness built on generated companies with known answers.

**[Clickmoji Shop](https://github.com/GhenovNik/clickmoji-shop) — emoji-first shopping list with AI image generation** *(public)*
Every product is an emoji, and AI generates one when the standard set has none. Versioned prompts under contract tests, spending limits on generation, full CI with Playwright E2E. [Try it live](https://clickmoji-shop.vercel.app).

**Estimate Risk Review Layer — AI solution discovery case study**
Self-initiated discovery at a commercial roofing contractor: field interviews, bottleneck mapping, feasibility research, and a human-in-the-loop solution design.

## How I work

Architecture first: decompose the problem, define the contracts, then write the code. Human-in-the-loop wherever consequences are real. Evaluation as infrastructure, not an afterthought.
