import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class NotebookCleanupTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(suffix=".ipynb")
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "example.ipynb"
        self.command = [sys.executable, str(Path(__file__).with_name("notebook-cleanup.py"))]

    def test_repairs_widgets_and_preserves_original(self):
        metadata = {"widgets": {"missing": {}, "existing": {"state": {"x": 1}}}}
        original = json.dumps({"metadata": metadata, "cells": [{"metadata": metadata}]})
        self.source.write_text(original)
        subprocess.run([*self.command, self.source], check=True)
        self.assertEqual(self.source.read_text(), original)
        result = json.loads(self.source.with_name("example_fixed.ipynb").read_text())
        for item in (result, result["cells"][0]):
            widgets = item["metadata"]["widgets"]
            self.assertEqual(widgets["missing"]["state"], {})
            self.assertEqual(widgets["existing"]["state"], {"x": 1})

    def test_refuses_source_overwrite(self):
        for path in (self.source, self.source.with_suffix(".json")):
            path.write_text('{"cells":[]}')
            args = [path, path] if path == self.source else [path]
            result = subprocess.run([*self.command, *args], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(path.read_text(), '{"cells":[]}')
