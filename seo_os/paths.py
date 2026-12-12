"""Repository-relative paths for the local application."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs"
FIXTURES = ROOT / "fixtures"
ARTIFACTS = ROOT / "artifacts"
EVIDENCE = ARTIFACTS / "evidence"
