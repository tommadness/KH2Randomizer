"""
Compatibility and performance patches for third-party libraries.

Import this module before importing kh2fmbr/khbr.
"""
import functools
import hashlib
import os
import pickle
import tempfile
from typing import Any, Union

import yaml

from Module import platformutils

# Parsing a file smaller than this is about as fast as reading its cached copy from disk
_MIN_DISK_CACHE_SIZE = 100_000

# Works out the type of every value that's read, and the same few values come up over and over
_resolve = functools.lru_cache(maxsize=65536)(yaml.resolver.Resolver().resolve)


# PyYAML uses its pure Python parser unless told otherwise, and that took most of the time needed to make a seed. The C
# version comes with the same package, except for unusual builds, so fall back to the Python one there.
class _FastLoader(getattr(yaml, "CSafeLoader", yaml.SafeLoader)):
    resolve = staticmethod(_resolve)


@functools.lru_cache(maxsize=2048)
def _parse_and_pickle(content: Union[str, bytes]) -> bytes:
    """
    Parses YAML and returns the result pickled. Unpickling is a lot faster than parsing, and gives every caller their own
    copy to modify. Results for big files (all of them bundled game data) are also kept on disk between launches.
    """
    if len(content) < _MIN_DISK_CACHE_SIZE:
        return pickle.dumps(yaml_load(content, Loader=_FastLoader))

    raw = content if isinstance(content, bytes) else content.encode("utf-8", "surrogatepass")
    # shortcut: files of older versions are never removed (~3 MB each time the game data changes), clean up if that grows
    cache_file = platformutils.application_data_directory() / "cache" / "yaml" / hashlib.sha256(raw).hexdigest()
    try:
        pickled = cache_file.read_bytes()
        pickle.loads(pickled)
        return pickled
    except Exception:
        pass  # not cached yet, or damaged

    pickled = pickle.dumps(yaml_load(content, Loader=_FastLoader))
    try:
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=cache_file.parent, delete=False) as temp_file:
            temp_file.write(pickled)
        os.replace(temp_file.name, cache_file)
    except OSError:
        pass  # only costs time on the next launch
    return pickled


def _load(stream, Loader=None) -> Any:
    # kh2fmbr calls yaml.load without a Loader, which PyYAML 6 no longer allows. PyYAML 5.x used FullLoader with a
    # warning; the data files involved are plain YAML, so the safe loader suffices.
    if Loader not in (None, yaml.SafeLoader, yaml.FullLoader):
        return yaml_load(stream, Loader=Loader)
    return pickle.loads(_parse_and_pickle(stream.read() if hasattr(stream, "read") else stream))


# yaml.safe_load goes through yaml.load, so this covers everything here and in kh2fmbr
yaml_load = yaml.load
yaml.load = _load
