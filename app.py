from nicegui import ui

import pages.breeders
import pages.index
import pages.plants
import pages.strains  # noqa: F401
from config import get_settings
from database import create_db_and_tables


def main() -> None:
    settings = get_settings()
    create_db_and_tables()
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
