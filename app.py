from nicegui import ui

import pages.index  # noqa: F401
from config import get_settings


def main() -> None:
    settings = get_settings()
    ui.run(
        host=settings["host"],
        port=settings["port"],
        title=settings["title"],
        reload=settings["reload"],
        storage_secret=settings["storage_secret"],
        favicon=settings["favicon"],
        show=False,
    )


if __name__ in {"__main__", "__mp_main__"}:
    main()
