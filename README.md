# Plant Manager

A cannabis grow-management app built with NiceGUI (https://nicegui.io).

## Requirements

- uv (https://docs.astral.sh/uv/) >= 0.5
- Python 3.12

## Setup

uv sync --group dev

## Development (with auto-reload)

APP_RELOAD=true uv run python app.py

## Production start

uv run plant-manager-app

## Lint & format

uv run ruff check .
uv run ruff format .

## Project structure

app.py            # entry point, calls ui.run()
config.py         # server settings from env vars
pages/            # routes (@ui.page decorators)
components/       # reusable UI components
models/           # Pydantic data models

## Configuration

HOST            Default: 0.0.0.0      Purpose: Bind address
PORT            Default: 8080         Purpose: Port
APP_TITLE       Default: Plant Manager  Purpose: Browser tab title
APP_RELOAD      Default: false        Purpose: Auto-reload on file changes
STORAGE_SECRET  Default: (unset)      Purpose: Enables per-user storage
DATABASE_URL   Default: sqlite:///plant_manager.db   Purpose: SQLite database location