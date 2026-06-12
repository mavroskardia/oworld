# Overworld

Overworld is an RPG I wrote to learn game design. It does not have a finished
story, but all of the pieces to make the game are there to use.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/) for environment management
- [pygame-ce](https://github.com/pygame-community/pygame-ce) (installed automatically; imports as `pygame`)

## Setup

```bash
uv sync
```

## Run

From the repository root:

```bash
uv run oworld
```

In-game console (` backtick): type `s.setup()` to spawn test content.

## Test

```bash
uv run pytest
```
