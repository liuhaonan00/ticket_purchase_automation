import subprocess
import sys
from importlib.metadata import version
from pathlib import Path
from shutil import which


def test_installed_cli_reports_project_version():
    command = which("ticket-purchase", path=str(Path(sys.executable).parent))
    assert command is not None
    result = subprocess.run([command, "--version"], capture_output=True, text=True, check=True)
    assert result.stdout.strip() == version("ticket-purchase-automation")
