from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List


@dataclass(frozen=True)
class Task:
    task_id: str
    prompt: str
    source_video: str | None
    duration_s: float | None
    resolution: str | None
    fps: int | None
    tags: List[str]


@dataclass(frozen=True)
class Metric:
    module: str
    metric_name: str
    score: float
    scale: str
    unit: str | None
    task_id: str
    details: Dict[str, Any]


@dataclass(frozen=True)
class EvalContext:
    run_id: str
    model: str
    seed: int


class Module:
    name: str = "base"

    def evaluate(self, task: Task, context: EvalContext) -> Iterable[Metric]:
        raise NotImplementedError
