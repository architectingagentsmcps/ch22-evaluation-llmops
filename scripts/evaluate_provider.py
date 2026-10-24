"""Run the shared Workbench native-provider evaluator without duplicating its runtime."""

import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--workbench-backend", type=Path,
                        default=Path(__file__).resolve().parents[3] / "book-companion/backend")
    parser.add_argument("--no-mock", action="store_true",
                        help="Select and authorize actual, potentially paid Azure evaluation calls.")
    args, remaining = parser.parse_known_args()
    backend = args.workbench_backend.resolve()
    if not (backend / "app/provider_evaluation.py").is_file():
        print("Workbench evaluator missing. Extract the complete companion ZIP or pass "
              "--workbench-backend /path/to/book-companion/backend.", file=sys.stderr)
        sys.exit(2)
    sys.path.insert(0, str(backend))
    if args.no_mock:
        from app.azure_cli import main as evaluate
        sys.argv = [sys.argv[0], "evaluate", "--no-mock", *remaining]
    else:
        from app.provider_evaluation import main as evaluate
        sys.argv = [sys.argv[0], *remaining]
    evaluate()


if __name__ == "__main__":
    main()
