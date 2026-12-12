"""Verify the optional private study in isolation without altering its source files."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import json
import subprocess
import sys
import tempfile

from seo_os.paths import ROOT


def main():
    study = ROOT / "research"
    outputs = (
        "field/comparison.json",
        "history/evidence/archive_comparison.json",
        "field/domains.csv",
        "field/owner/summary.json",
        "field/followup.json",
    )
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        copytree(study, work / "research", ignore=ignore_patterns("__pycache__"))
        for name in outputs:
            if not (study / name).is_file():
                raise SystemExit(f"Missing local study output {name}")
            # Move only the disposable copy so a no-op cannot pass.
            (work / "research" / name).rename(work / Path(name).name)
        for module in ("field.analyze", "history.compare_snapshots", "field.summarize", "field.followup"):
            subprocess.run([sys.executable, "-m", "research." + module], cwd=work,
                           stdout=subprocess.DEVNULL, check=True)
        for name in outputs:
            expected = (study / name).read_bytes()
            actual = (work / "research" / name).read_bytes()
            if actual != expected:
                if name.endswith(".json") and json.loads(expected) == json.loads(actual):
                    print(name, "equal JSON values")
                else:
                    raise SystemExit(f"Mismatch in {name}")
            else:
                print(name, "identical bytes")


if __name__ == "__main__":
    main()
