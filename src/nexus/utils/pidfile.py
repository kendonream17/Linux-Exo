from __future__ import annotations

import os
from typing import Final

from nexus_pyo3_bindings import Pidfile, PidfileError

from nexus.shared.constants import NEXUS_PID_FILE

_PIDFILE_MODE: Final = 0o600


class PidfileLockError(RuntimeError):
    pass


def acquire_nexus_pidfile() -> Pidfile:
    path = NEXUS_PID_FILE
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        pidfile = Pidfile(path, _PIDFILE_MODE)
        pidfile.write()
    except (OSError, PidfileError) as exception:
        raise PidfileLockError(
            f"Failed to acquire Nexus pidfile at {path}: {exception}"
        ) from exception

    return pidfile
