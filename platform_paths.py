"""Shared cache location for the native dock and collectors."""
import json
import os
from pathlib import Path
import sys
import tempfile


def write_private_json(path, data):
    """Replace a JSON file atomically with a temporary file private to its owner."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    handle, name = tempfile.mkstemp(dir=path.parent, prefix='.' + path.stem + '-')
    try:
        with os.fdopen(handle, 'w', encoding='utf-8') as stream:
            json.dump(data, stream, separators=(',', ':'))
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def cache_dir(home=None, platform=None):
    home = Path.home() if home is None else Path(home)
    platform = sys.platform if platform is None else platform
    if platform == 'darwin':
        return home / 'Library/Application Support/Mako Capacity'
    if platform == 'win32':
        return Path(os.environ.get('LOCALAPPDATA', home / 'AppData/Local')) / 'mako-capacity'
    return Path(os.environ.get('XDG_CACHE_HOME', home / '.cache')) / 'mako-capacity'
