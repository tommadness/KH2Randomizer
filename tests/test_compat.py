import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

from Module import compat


class Tests(unittest.TestCase):

    def test_loads_are_independent_copies(self):
        yaml.safe_load("a: [1, 2]")["a"].append(3)
        self.assertEqual({"a": [1, 2]}, yaml.safe_load("a: [1, 2]"))

    def test_disk_cache(self):
        content = "a: b\n" + "#" * compat._MIN_DISK_CACHE_SIZE
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch("Module.platformutils.application_data_directory", return_value=Path(folder)):
            for damaged in (b"", b"not a pickle"):
                compat._parse_and_pickle.cache_clear()
                self.assertEqual({"a": "b"}, yaml.safe_load(content))
                cache_file, = Path(folder).rglob("cache/yaml/*")
                good = cache_file.read_bytes()

                cache_file.write_bytes(damaged)
                compat._parse_and_pickle.cache_clear()
                self.assertEqual({"a": "b"}, yaml.safe_load(content))
                self.assertEqual(good, cache_file.read_bytes())


if __name__ == '__main__':
    unittest.main()
