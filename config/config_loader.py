import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env", override=False)

_CONFIG_PATH = Path(__file__).parent / "config.yaml"

def _load_yaml() -> dict:
    """Parses config.yaml and returns the raw dictionary."""
    with open(_CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


_raw = _load_yaml()


class _App:
    BASE_URL:   str = os.getenv("BASE_URL",  _raw["application"]["base_url"])
    LOGIN_PATH: str = _raw["application"]["login_path"]
    FULL_URL:   str = BASE_URL + LOGIN_PATH

class _Credentials:
    ADMIN_USERNAME: str = os.getenv("ADMIN_USERNAME", _raw["credentials"]["admin_username"])
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", _raw["credentials"]["admin_password"])

class _Browser:
    NAME:          str  = os.getenv("BROWSER",   _raw["browser"]["name"]).lower()
    HEADLESS:      bool = os.getenv("HEADLESS",  str(_raw["browser"]["headless"])).lower() == "true"
    WINDOW_SIZE:   str  = _raw["browser"]["window_size"]
    IMPLICIT_WAIT: int  = int(_raw["browser"]["implicit_wait"])
    EXPLICIT_WAIT: int  = int(_raw["browser"]["explicit_wait"])

class _DataFiles:
    _BASE = Path(__file__).parent.parent
    EXCEL: Path = _BASE / _raw["data_files"]["excel"]
    CSV:   Path = _BASE / _raw["data_files"]["csv"]

class _Reporting:
    _BASE = Path(__file__).parent.parent
    HTML_REPORT:    str = str(_BASE / _raw["reporting"]["html_report"])
    LOG_FILE:       str = str(_BASE / _raw["reporting"]["log_file"])
    SCREENSHOT_DIR: str = str(_BASE / _raw["reporting"]["screenshot_dir"])


class _TestUsers:
    NEW_USERNAME:  str = _raw["test_users"]["new_user"]["username"]
    NEW_PASSWORD:  str = _raw["test_users"]["new_user"]["password"]
    ROLE:          str = _raw["test_users"]["new_user"]["role"]
    EMPLOYEE_NAME: str = _raw["test_users"]["new_user"]["employee_name"]
    STATUS:        str = _raw["test_users"]["new_user"]["status"]

class _Leave:
    LEAVE_TYPE: str = _raw["leave"]["leave_type"]
    FROM_DATE:  str = _raw["leave"]["from_date"]
    TO_DATE:    str = _raw["leave"]["to_date"]
    COMMENT:    str = _raw["leave"]["comment"]

class _Claim:
    EVENT:    str = _raw["claim"]["event"]
    CURRENCY: str = _raw["claim"]["currency"]
    REMARKS:  str = _raw["claim"]["remarks"]


class Config:
    """
    Single access config object.
    Usage:
        from config.config_loader import Config
        url = Config.App.FULL_URL
    """
    App         = _App()
    Credentials = _Credentials()
    Browser     = _Browser()
    DataFiles   = _DataFiles()
    Reporting   = _Reporting()
    TestUsers   = _TestUsers()
    Leave       = _Leave()
    Claim       = _Claim()


