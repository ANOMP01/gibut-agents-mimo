# Gibut Agents MiMo

Gibut Agents is a modular multi-agent AI prediction prototype powered by MiMo reasoning.

The project uses several specialized agents to analyze crypto and community prediction topics from different perspectives. Each agent generates a decision, confidence score, and reasoning output. The final result is produced through weighted ensemble voting and saved into SQLite memory for later review and evaluation.

## Key Features

- MiMo-based reasoning layer
- Multi-agent swarm architecture
- Weighted ensemble voting
- Confidence scoring
- SQLite prediction memory
- Prediction history
- Manual outcome evaluation
- Modular structure for future MiMo API integration

## Problem

Crypto and community analysis often suffers from single-model bias, overconfidence, and hype-driven reasoning. Gibut Agents reduces this issue by combining multiple agent perspectives before producing a final prediction.

## Agents

### MimoCore

The main reasoning agent based on the MiMo model interface.

### CryptoBull

An optimistic agent that detects market narratives, crypto momentum, and trend signals.

### SkepticGuard

A risk-aware agent that identifies hype, scam signals, weak assumptions, and overconfidence.

### NewsWatcher

A contextual agent designed to represent news and event sentiment.

## System Flow

```txt
User Topic
   ↓
MimoCore
CryptoBull
SkepticGuard
NewsWatcher
   ↓
Weighted Ensemble Voting
   ↓
Final Prediction
   ↓
SQLite Memory Storage
   ↓
Manual Evaluation / Feedback
```

## Project Structure

```txt
main.py
requirements.txt
config/
  agents.json
src/gibut_agents/
  agents/
    base.py
    crypto.py
    skeptic.py
    news.py
    mimo_agent.py
  models/
    mimo.py
  core/
    engine.py
  swarm/
    ensemble.py
  memory/
    sqlite_store.py
data/
```

## Installation

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run a prediction:

```bash
python main.py predict --topic "Will crypto AI agents trend this month?" --domain crypto
```

Show prediction history:

```bash
python main.py history
```

Resolve a prediction manually:

```bash
python main.py resolve --id 1 --outcome true
```

Run the demo:

```bash
python main.py run-demo
```

## MiMo Model Layer

The project includes a local MiMo base model interface:

```txt
src/gibut_agents/models/mimo.py
```

This is currently a prototype placeholder, not the official MiMo API. The interface is separated so it can later be replaced with a real MiMo API, local LLM, or OpenAI-compatible model endpoint.

## Roadmap

- Connect to the real MiMo API
- Add market/news data ingestion
- Add RAG-based memory
- Add Streamlit dashboard
- Add Telegram/Discord integration
- Add on-chain agent registry
- Add automated scoring and agent improvement loop

## Grant Description

Gibut Agents is a prototype multi-agent prediction system powered by MiMo reasoning. The system uses specialized agents such as MimoCore, CryptoBull, SkepticGuard, and NewsWatcher to analyze crypto and community prediction topics from multiple perspectives.

Each agent generates a prediction, confidence score, and reasoning output. The final result is produced through weighted ensemble voting and saved into SQLite memory so predictions can be reviewed and evaluated later.

The project is designed as a scalable foundation for future on-chain AI agents, crypto research assistants, and autonomous prediction workflows.
