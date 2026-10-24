"""Run the shared Workbench native-provider evaluator without duplicating its runtime."""

import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--workbench-backend", type=Path,
                        default=Path(__file__).resolve().parents[3] / "book-companion/backend")
    args, remaining = parser.parse_known_args()
    backend = args.workbench_backend.resolve()
    if not (backend / "app/provider_evaluation.py").is_file():
        print("Workbench evaluator missing. Extract the complete companion ZIP or pass "
              "--workbench-backend /path/to/book-companion/backend.", file=sys.stderr)
        sys.exit(2)
    sys.path.insert(0, str(backend))
    from app.provider_evaluation import main as evaluate
    sys.argv = [sys.argv[0], *remaining]
    evaluate()


if __name__ == "__main__":
    main()
