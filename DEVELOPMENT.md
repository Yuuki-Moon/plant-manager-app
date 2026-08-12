# Development Cheatsheet
## Practical, repeatable recipes for developing this app, proven against the current codebase.
Contents
1. Run & refresh
2. Add a dependency
3. Create a page
4. Create a root-level file
5. Create a model
6. Work with the database
7. Lint & format
8. Pitfalls
1. Run & refresh

## Development (with auto-reload):
APP_RELOAD=true uv run python app.py

## Production / plain start:
uv run plant-manager-app

## After ANY change to pyproject.toml, re-sync the environment:
uv sync --group dev

Never edit uv.lock by hand — uv regenerates it.

2. Add a dependency
App dependency (ships with the app):
uv add <package>
Dev-only tool (ruff, pytest):
uv add --group dev <package>
Then re-sync: uv sync --group dev.
3. Create a page
Four steps:
1) Create pages/<name>.py:
from nicegui import ui

from components.navbar import navbar


@ui.page("/<route>")
def <name>() -> None:
    navbar()
2) Register it in app.py. Page imports are side-effect imports — they
must exist to register the route, but ruff flags them as unused. Only the
LAST page import gets the noqa:
import pages.<one>
import pages.<two>
import pages.<new>  # noqa: F401
(If ruff reports a noqa as "unused" / RUF100, move it to the last import.)
3) Add a tab in components/navbar.py:
ui.tab("<Label>").on("click", lambda: ui.navigate.to("/<route>"))
NOTE: ui.tab has no on_click= keyword in NiceGUI 3.15 — use .on("click", ...).
4) Verify: uv run ruff check .
4. Create a root-level .py file
Root-level files (app.py, config.py, database.py, ...) are py-modules.
The project uses a flat layout, so every new root file MUST be listed in
pyproject.toml or the app cannot import it:
[tool.setuptools]
py-modules = ["app", "config", "database", "<new>"]
packages = ["pages", "components", "models"]
Then re-sync: uv sync --group dev.
New folders (e.g. a services package) must be added to packages the same way.
5. Create a model
Two flavors:
5a. Plain Pydantic (in-memory, no persistence) — models/<name>.py:
from pydantic import BaseModel

from .enums import SomeEnum


class Thing(BaseModel):
    id: int
    name: str
    field: SomeEnum = SomeEnum.X
Shared enums live in models/enums.py; import them with the RELATIVE import
from .enums import ....
5b. SQLModel table (persistent, SQLite) — models/<name>.py:
from sqlmodel import Field, SQLModel


class Thing(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    extra: str = ""
table=True turns the class into a real SQLite table. id is auto-generated
by SQLite on insert — never pass it yourself.
Register the new table: tables register on SQLModel.metadata at IMPORT
time, so database.py must import the model before create_db_and_tables()
runs. Add it there:
from models.<name> import Thing  # noqa: F401
6. Work with the database
database.py already exists — do not duplicate it:
engine = create_engine(url, connect_args={"check_same_thread": False})

def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)
- check_same_thread=False is required because NiceGUI handlers run on
worker threads.
- app.py calls create_db_and_tables() in main() before ui.run().
create_all is idempotent (safe under reload).
Query (read):
from sqlmodel import Session, select

from database import engine

with Session(engine) as session:
    items = session.exec(select(Thing)).all()
Insert (write):
with Session(engine) as session:
    session.add(Thing(name="x"))
    session.commit()   # required to persist; also fills thing.id
Refresh a page after a write: wrap the list/table in @ui.refreshable and
call .refresh() from the handler.
DB file: plant_manager.db at project root (from config.py →
database_url). Ignored via *.db in .gitignore.
7. Lint & format
uv run ruff check .            # find problems
uv run ruff format .           # auto-format (whitespace only, safe)
uv run ruff format --check .   # dry-run
Rules that matter here:
- Max line length 88 — long lines get wrapped.
- Side-effect imports need # noqa: F401 — but only when actually needed
(an unused noqa is flagged as RUF100).
- Prefer combined with statements: with ui.header(), ui.tabs(): instead
of nested blocks (SIM117).
8. Pitfalls (every one hit in this project)
- Tab clicks: ui.tab(...).on("click", handler) — there is no on_click kwarg.
- Port in use / zombie server: pkill -f "python3 app.py", then verify
lsof -nP -iTCP:8080 -sTCP:LISTEN prints nothing. Always Ctrl+C the dev
server in its own terminal.
- Reload worker: the main guard must be
if __name__ in {"__main__", "__mp_main__"}: and reload only works when
running python app.py (not the console script).
- .env is NOT auto-loaded. Use inline env vars (APP_RELOAD=true ...)
or uv run --env-file .env ....
- storage_secret: per-user sessions reset on every reload unless
STORAGE_SECRET is set.
- After editing pyproject.toml ALWAYS re-sync before running.