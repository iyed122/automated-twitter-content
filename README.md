<div align="center">

# 🐦 AI Twitter Content Crew

### Autonomous multi-agent system that researches trends and writes & posts tweets — powered by LLaMA 3, Groq, and CrewAI

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/CrewAI-multi--agent-FF5A36)](https://github.com/joaomdmoura/crewAI)
[![LLaMA 3](https://img.shields.io/badge/LLaMA_3-Meta-0467DF?logo=meta&logoColor=white)](https://ai.meta.com/llama/)
[![Groq](https://img.shields.io/badge/Inference-Groq_Cloud-F55036)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## 📖 Overview

**AI Twitter Content Crew** is an autonomous content pipeline. Give it a *niche*
(e.g. "machine learning", "fitness", "personal finance") and a team of three
specialized AI agents will:

1. **Discover** what's trending in that niche right now,
2. **Research** each trend across the open web, and
3. **Write** five publish-ready tweets — then post them to X/Twitter automatically.

It's built on the **CrewAI** multi-agent framework, with **LLaMA 3** served at
high speed through **Groq Cloud**, and a small toolkit for Google Trends,
Google Search, and live web scraping.

> ⚠️ **Demo / portfolio project.** Posting is automated — run it against a test
> account first, and consider adding the human-in-the-loop approval step noted
> in the roadmap before pointing it at a real account.

---

## 🎬 Demo

📺 **Video walkthrough:** _coming soon — link will be added here_

<!-- Replace the line above with: [![Watch the demo](docs/assets/screenshot-cli.png)](YOUR_YOUTUBE_LINK) -->

| Crew running in the terminal | Resulting tweet |
| :--------------------------: | :-------------: |
| _add `docs/assets/screenshot-cli.png`_ | _add `docs/assets/screenshot-tweet.png`_ |

---

## 🏗️ Architecture

<div align="center">
  <img src="docs/assets/architecture.svg" alt="System architecture" width="850"/>
</div>

The crew runs as a **sequential pipeline** — each agent's output becomes the
next agent's context:

```mermaid
flowchart LR
    U([User: niche]) --> O[CrewAI Orchestrator<br/>sequential process]
    O --> A1[Agent 1<br/>Trending Topic Researcher]
    A1 --> A2[Agent 2<br/>Content Researcher]
    A2 --> A3[Agent 3<br/>Twitter Content Creator]
    A3 --> P[Tweet parser<br/>LLM → JSON array]
    P --> T[Tweepy → X/Twitter]

    subgraph Tools
      TR[TrendsTools<br/>pytrends]
      SE[SearchTools<br/>Serper.dev]
      BR[BrowserTools<br/>BeautifulSoup + LLM]
    end

    A1 -.-> TR & SE & BR
    A2 -.-> SE & BR
    A3 -.-> SE & BR

    L[(Groq Cloud<br/>LLaMA 3 70B)] -.reasoning.- O
```

---

## 🤖 The Agents

| Agent | Role | Tools | Output |
| ----- | ---- | ----- | ------ |
| **Trending Topic Researcher** | Finds current trending searches in the niche | Trends · Search · Browser | List of trending topics |
| **Content Researcher** | Deep research on each topic (stats, angles, controversies) | Search · Browser | Topic → research map |
| **Twitter Content Creator** | Crafts 5 structured, high-impact tweets | Search · Browser | Array of tweets |

Each tweet follows a deliberate structure: **hook → value/insight → call to
action → 2–3 hashtags**.

---

## 🧰 The Tools

| Tool | Backend | Purpose |
| ---- | ------- | ------- |
| `TrendsTools` | [pytrends](https://github.com/GeneralMills/pytrends) | Pull trending Google searches for a niche |
| `SearchTools` | [Serper.dev](https://serper.dev) | Programmatic Google Search results |
| `BrowserTools` | `requests` + `BeautifulSoup` + LLM | Scrape a page and summarize it via LLaMA 3 |

---

## 🛠️ Tech Stack

- **Orchestration:** CrewAI (`crewai`, `crewai_tools`)
- **LLM:** Meta LLaMA 3 (70B) via **Groq Cloud** (`groq`, `langchain-groq`)
- **Tooling/glue:** LangChain tools, Pydantic
- **Data/web:** pytrends, Serper API, BeautifulSoup, requests, pandas
- **Publishing:** Tweepy (X/Twitter API v2, OAuth 1.0a)
- **Config:** python-dotenv

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- A [Groq API key](https://console.groq.com/keys)
- A [Serper.dev API key](https://serper.dev)
- A [Twitter/X Developer account](https://developer.twitter.com) with **Read + Write** access

### Installation

```bash
# 1. Clone
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# 2. Create & activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure secrets
cp .env.example .env              # then edit .env with your real keys
```

### Run it

```bash
# Full multi-agent pipeline: research → write → auto-post
python main.py

# Lightweight single-shot generator + poster (no research crew)
python mainpost.py
```

You'll be prompted for a niche. The crew does the rest.

---

## 📂 Project Structure

```
.
├── main.py                 # Full CrewAI pipeline + tweet parsing + posting
├── mainpost.py             # Minimal one-shot tweet generator + poster
├── agents.py               # The three agent definitions
├── tasks.py                # Task definitions for each agent
├── chat_groq_manager.py    # Builds the Groq-backed LLM (ChatGroq)
├── tools/
│   ├── trends_tools.py     # Google Trends (pytrends)
│   ├── search_tools.py     # Google Search (Serper)
│   └── browser_tools.py    # Scrape + summarize
├── docs/assets/            # Architecture diagram, screenshots, demo media
├── requirements.txt
├── .env.example            # Template — copy to .env
└── README.md
```

---

## 🗺️ Roadmap

- [ ] Human-in-the-loop approval before any tweet is published
- [ ] Scheduler (cron / GitHub Actions) for unattended runs
- [ ] Multi-platform support (LinkedIn, Threads, Bluesky)
- [ ] Unit tests for tools and tweet-parsing logic
- [ ] Web dashboard to review and edit drafts

---

## 🔐 Security Note

Never commit your `.env`. API keys and Twitter tokens grant full access to your
accounts. This repo's `.gitignore` excludes `.env` by default — keep it that
way, and rotate any key that may have been exposed.

---

## 📄 License

Released under the [MIT License](LICENSE).

---

<div align="center">
<sub>Built with CrewAI · LLaMA 3 · Groq — a demonstration of practical multi-agent GenAI.</sub>
</div>
