
from pathlib import Path

APP_NAME = "RecallOS"
APP_VERSION = "0.1.0"

APP_DATA_DIR = Path.home() / "AppData" / "Roaming" / "RecallOS"

DATABASE_DIR = APP_DATA_DIR / "data"
DATABASE_PATH = DATABASE_DIR / "recallos.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"
