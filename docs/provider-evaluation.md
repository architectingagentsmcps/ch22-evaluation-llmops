# Transfer the evaluation gate to a provider-native loop

The existing chapter app remains standalone and deterministic. This optional
extension deliberately reuses the **Workbench** evaluator rather than duplicating
its tool runtime in the chapter repository.

Extract the complete companion ZIP, which includes both repositories in the
expected sibling layout. Create the Workbench Python 3.12 environment and install
`book-companion/backend/requirements.lock` as described in its README. From the
Chapter 22 repository run:

```bash
../../book-companion/.venv/bin/python scripts/evaluate_provider.py
../../book-companion/.venv/bin/python scripts/evaluate_provider.py --max-requests 1
```

The first command produces 12 passing fixture rows, two prompt versions and no
live inference. The second returns exit `2` with an exhausted request budget and
explicit not-run rows. For independently cloned folders, pass
`--workbench-backend /absolute/path/to/book-companion/backend`; missing source
fails visibly rather than falling back to another evaluator.

Study `scripts/evaluate_provider.py` and the shared
`backend/app/provider_evaluation.py`. The launcher passes arguments through to
the tested implementation. Its use of the neighboring Workbench is limited to
this optional exercise; the original chapter API and Docker stack are unchanged.

For opt-in live inference, private environment variables, consent, per-request
limits, report fields, cost estimation and interpretation, follow the complete
Workbench guide `docs/learning-provider-evaluation.md`, reproduced in this
chapter's advanced walkthrough. Do not enable live calls merely to verify
installation.

After approved private Azure configuration, the consistent short form is
`../../book-companion/.venv/bin/python scripts/evaluate_provider.py --no-mock`.
It selects the same Azure evaluator and explicitly authorizes potentially paid
calls. It does not enable another provider, ignore failed gates or fall back
to fixtures. Do not combine it with a conflicting `--provider` selector.

Compare the native loop's exact task-answer gate with the original
`pilot/evaluation.py` holdouts. The fixture verifies plumbing; only a separately
authorized actual model run can supply model-behavior observations. Neither
small suite certifies pedagogy, security or production readiness.
