# agent-monitoring-dashboard

Real-time Streamlit dashboard of agent runs: cost, tokens, errors, outputs (reads a JSONL run log).

## Installation

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Usage

```bash
streamlit run dashboard.py
```

Append run records to `runs.jsonl` from your agents to populate it.
## Model

`claude-sonnet-4-20250514` (Anthropic Python SDK).

## License

MIT
