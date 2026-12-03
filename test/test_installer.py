import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import versioneer


class Installer(unittest.TestCase):
    def test_setup_with_pyproject_only(self):
        with tempfile.TemporaryDirectory() as root:
            project = Path(root)
            package = project / "sample"
            package.mkdir()
            (project / "pyproject.toml").write_text(
                '[tool.versioneer]\n'
                'VCS = "git"\n'
                'style = "pep440"\n'
                'versionfile_source = "sample/_version.py"\n',
                encoding="utf-8",
            )
            subprocess.run(["git", "init", "-q"], cwd=project, check=True)
            result = subprocess.run(
                [sys.executable, versioneer.__file__, "setup"],
                cwd=project,
                capture_output=True,
                text=True,
            )

            self.assertTrue((package / "_version.py").is_file())
            self.assertEqual(result.returncode, 0, result.stderr)
