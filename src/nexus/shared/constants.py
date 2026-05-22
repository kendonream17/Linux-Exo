import os
from pathlib import Path

from nexus.utils.dashboard_path import find_dashboard, find_resources

_NEXUS_HOME_ENV = os.environ.get("NEXUS_HOME", None)


def _get_xdg_dir(env_var: str, fallback: str) -> Path:
    """Get the Linux XDG directory, with NEXUS_HOME taking precedence."""

    if _NEXUS_HOME_ENV is not None:
        return Path.home() / _NEXUS_HOME_ENV

    xdg_value = os.environ.get(env_var, None)
    if xdg_value is not None:
        return Path(xdg_value) / "nexus"
    return Path.home() / fallback / "nexus"


NEXUS_CONFIG_HOME = _get_xdg_dir("XDG_CONFIG_HOME", ".config")
NEXUS_DATA_HOME = _get_xdg_dir("XDG_DATA_HOME", ".local/share")
NEXUS_CACHE_HOME = _get_xdg_dir("XDG_CACHE_HOME", ".cache")

# Default models directory (always included as first entry in writable dirs)
_NEXUS_DEFAULT_MODELS_DIR_ENV = os.environ.get("NEXUS_DEFAULT_MODELS_DIR", None)
NEXUS_DEFAULT_MODELS_DIR = (
    Path(_NEXUS_DEFAULT_MODELS_DIR_ENV).expanduser()
    if _NEXUS_DEFAULT_MODELS_DIR_ENV is not None
    else NEXUS_DATA_HOME / "models"
)


def _parse_colon_dirs(env_var: str) -> tuple[Path, ...]:
    raw = os.environ.get(env_var, None)
    if raw is None:
        return ()
    return tuple(Path(p).expanduser() for p in raw.split(":") if p)


# Read-only model directories (colon-separated). Never written to or deleted from.
_NEXUS_MODELS_READ_ONLY_DIRS_ENV = _parse_colon_dirs("NEXUS_MODELS_READ_ONLY_DIRS")
# Writable model directories (colon-separated). Default dir is always prepended.
_NEXUS_MODELS_DIRS_ENV = _parse_colon_dirs("NEXUS_MODELS_DIRS")

# If a directory appears in both lists, treat it as read-only.
_read_only_set = frozenset(_NEXUS_MODELS_READ_ONLY_DIRS_ENV)
NEXUS_MODELS_DIRS: tuple[Path, ...] = tuple(
    d
    for d in (NEXUS_DEFAULT_MODELS_DIR, *_NEXUS_MODELS_DIRS_ENV)
    if d not in _read_only_set
)
NEXUS_MODELS_READ_ONLY_DIRS: tuple[Path, ...] = _NEXUS_MODELS_READ_ONLY_DIRS_ENV

_RESOURCES_DIR_ENV = os.environ.get("NEXUS_RESOURCES_DIR", None)
RESOURCES_DIR = (
    find_resources() if _RESOURCES_DIR_ENV is None else Path.home() / _RESOURCES_DIR_ENV
)
_DASHBOARD_DIR_ENV = os.environ.get("NEXUS_DASHBOARD_DIR", None)


def _find_dashboard_dir() -> Path | None:
    try:
        return (
            find_dashboard()
            if _DASHBOARD_DIR_ENV is None
            else Path(_DASHBOARD_DIR_ENV).expanduser()
        )
    except FileNotFoundError:
        return None


DASHBOARD_DIR: Path | None = _find_dashboard_dir()

# Log files (data/logs or cache)
NEXUS_LOG_DIR = NEXUS_CACHE_HOME / "nexus_log"
NEXUS_LOG = NEXUS_LOG_DIR / "nexus.log"
NEXUS_RUNNER_LOG_DIR = NEXUS_LOG_DIR / "runner_log"
NEXUS_RUNNER_STDOUT_LOG = NEXUS_RUNNER_LOG_DIR / "stdout.log"
NEXUS_RUNNER_STDERR_LOG = NEXUS_RUNNER_LOG_DIR / "stderr.log"

NEXUS_TEST_LOG = NEXUS_CACHE_HOME / "nexus_test.log"
NEXUS_PID_FILE = NEXUS_CACHE_HOME / "nexus.pid"

# Identity (config)
NEXUS_NODE_ID_KEYPAIR = NEXUS_CONFIG_HOME / "node_id.keypair"
NEXUS_CONFIG_FILE = NEXUS_CONFIG_HOME / "config.toml"

# libp2p topics for event forwarding
LIBP2P_LOCAL_EVENTS_TOPIC = "worker_events"
LIBP2P_GLOBAL_EVENTS_TOPIC = "global_events"
LIBP2P_ELECTION_MESSAGES_TOPIC = "election_message"
LIBP2P_COMMANDS_TOPIC = "commands"

NEXUS_MAX_CHUNK_SIZE = 512 * 1024

NEXUS_CUSTOM_MODEL_CARDS_DIR = NEXUS_DATA_HOME / "custom_model_cards"

NEXUS_EVENT_LOG_DIR = NEXUS_DATA_HOME / "event_log"
NEXUS_IMAGE_CACHE_DIR = NEXUS_CACHE_HOME / "images"
NEXUS_TRACING_CACHE_DIR = NEXUS_CACHE_HOME / "traces"

NEXUS_ENABLE_IMAGE_MODELS = (
    os.getenv("NEXUS_ENABLE_IMAGE_MODELS", "false").lower() == "true"
)

NEXUS_OFFLINE = os.getenv("NEXUS_OFFLINE", "false").lower() == "true"

NEXUS_TRACING_ENABLED = os.getenv("NEXUS_TRACING_ENABLED", "false").lower() == "true"

ENABLE_DISAGGREGATION = os.getenv("ENABLE_DISAGGREGATION", "false").lower() == "true"

NEXUS_MAX_CONCURRENT_REQUESTS = int(os.getenv("NEXUS_MAX_CONCURRENT_REQUESTS", "8"))

NEXUS_MAX_INSTANCE_RETRIES = 5
