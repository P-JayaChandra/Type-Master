"""Central application settings and environment parsing."""
import os
from dataclasses import dataclass

def env_bool(name: str, default: bool=False) -> bool:
    value=os.getenv(name)
    if value is None: return default
    return value.strip().lower() in {"1","true","yes","on"}

def env_int(name: str, default: int, lower: int, upper: int) -> int:
    try: value=int(os.getenv(name,str(default)))
    except ValueError: value=default
    return max(lower,min(upper,value))

@dataclass(frozen=True)
class Settings:
    secret_key: str
    database_path: str
    debug: bool
    max_json_bytes: int
    leaderboard_limit: int
    session_cookie_secure: bool

def load_settings() -> Settings:
    return Settings(secret_key=os.getenv("TYPEMASTER_SECRET","development-only-change-me"),database_path=os.getenv("TYPEMASTER_DB","typemaster.db"),debug=env_bool("TYPEMASTER_DEBUG"),max_json_bytes=env_int("TYPEMASTER_MAX_JSON",16384,1024,1048576),leaderboard_limit=env_int("TYPEMASTER_LEADERBOARD_LIMIT",10,1,100),session_cookie_secure=env_bool("TYPEMASTER_SECURE_COOKIE"))

def public_settings(settings: Settings) -> dict:
    return {"debug":settings.debug,"leaderboard_limit":settings.leaderboard_limit,"session_cookie_secure":settings.session_cookie_secure,"max_json_bytes":settings.max_json_bytes}
