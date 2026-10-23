from uuid import UUID

from .capabilities import read_lesson, list_practice
from .network_math import calculate_ipv4
from .evaluation import CASES, VERSION, DATASET_SHA, EvalIn, EvalOut, initialize, read_run
from .evaluation_client import run_evaluation

MCP_TOOLS = [read_lesson, list_practice, calculate_ipv4]


def register(app, database, compare_handler, feature_tools):
    @app.get("/evaluation-dataset")
    def dataset():
        return {"version": VERSION, "sha256": DATASET_SHA, "cases": CASES,
                "scope": "Original separate retained inputs, not retrieved training/course material or exam items"}

    @app.post("/evaluations", response_model=EvalOut)
    async def run(request: EvalIn):
        return await run_evaluation(database(), request, feature_tools)

    @app.get("/evaluations/{identity}", response_model=EvalOut)
    def result(identity: UUID):
        return read_run(database(), identity)
