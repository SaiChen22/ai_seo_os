"""Optional development diagnostic. Requires explicit permission and consumes allowance."""
import argparse
import asyncio

from seo_os.cli import TV
from seo_os.demand import board, generate, read
from seo_os.paths import ARTIFACTS, CONFIG, FIXTURES


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-model", action="store_true", required=True)
    parser.add_argument("name")
    args = parser.parse_args()
    if not args.name.isidentifier():
        parser.error("Use a simple run name")
    out = ARTIFACTS / "runs" / args.name
    out.mkdir(parents=True, exist_ok=False)
    data = board(FIXTURES / read(CONFIG / "replay.json")["snapshot"])
    print(asyncio.run(generate(TV, data, read(CONFIG / "registry.json"), out, args.live_model)))


if __name__ == "__main__":
    main()
