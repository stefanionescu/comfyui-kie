"""Private, atomic storage outside the installed package."""

import os
import sys
from pathlib import Path
import tempfile

from ..state.errors import KIEError, ErrorCode
from ..config.storage import TEMPORARY_PREFIX, STATE_FOLDER_NAMES, PRIVATE_FOLDER_MODE, ENVIRONMENT_VARIABLES
from ..config.messages.settings import STATE_DIRECTORY_ABSOLUTE


def choose_state_directory() -> Path:
    """Choose the platform's private state folder, without creating it.

    Returns:
        The folder the environment names, or else the default folder of the platform.

    Raises:
        KIEError: When the environment names a relative folder.

    """
    override = os.environ.get(ENVIRONMENT_VARIABLES['STATE_DIRECTORY'])
    if override:
        path = Path(override).expanduser()
        if not path.is_absolute():
            raise KIEError(ErrorCode.CONFIGURATION, STATE_DIRECTORY_ABSOLUTE)
        return path
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / STATE_FOLDER_NAMES['DEFAULT']
    if sys.platform == 'win32':
        return Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData' / 'Local')) / STATE_FOLDER_NAMES['DEFAULT']
    return Path(os.environ.get('XDG_STATE_HOME', Path.home() / '.local' / 'state')) / STATE_FOLDER_NAMES['XDG']


def save_file(path: Path, content: bytes) -> None:
    """Replace one state file only after its complete private write succeeds.

    Args:
        path: The state file to replace.
        content: The complete content of the file.

    """
    path.parent.mkdir(parents=True, exist_ok=True, mode=PRIVATE_FOLDER_MODE)
    descriptor, temporary = tempfile.mkstemp(prefix=TEMPORARY_PREFIX, dir=path.parent)
    temporary_path = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


__all__ = ['choose_state_directory', 'save_file']
