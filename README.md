# Day 1 — CLI Chat

Day 1 of a 14-day AI builder sprint. A command-line chatbot that streams responses from Claude, holds multi-turn conversation memory, and tracks token usage and cost.

## What it does

- Streams responses token-by-token using the Anthropic SDK
- Maintains conversation history within a session (with `reset` command)
- Tracks input/output tokens and running cost per turn and total
- Configurable model via `.env` (defaults to Sonnet 4.6)

## Stack

- Python 3.9+
- `uv` for env and dependency management
- `anthropic` SDK
- `python-dotenv` for config

## Run it

```bash
uv add anthropic python-dotenv
echo "ANTHROPIC_API_KEY=your-key-here" > .env
uv run chat.py
```

## What I learned

- The Claude API is stateless — every call resends the full conversation
- System prompts go in a separate parameter, not in messages
- Output tokens cost ~5x input tokens, so prompt design directly drives unit economics
- Directed prompts produce shorter, sharper, cheaper responses than vague ones

## Next

Day 2 — structured outputs and tool use.