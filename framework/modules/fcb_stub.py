from __future__ import annotations

from typing import Iterable

from .base import EvalContext, Metric, Module, Task
from .utils import deterministic_score


class FCBStubModule(Module):
    name = "fcb"

    def evaluate(self, task: Task, context: EvalContext) -> Iterable[Metric]:
        score = deterministic_score(context.seed, self.name, "id_retention", task.task_id)
        yield Metric(
            module=self.name,
            metric_name="id_retention",
            score=score,
            scale="0-1",
            unit=None,
            task_id=task.task_id,
            details={},
        )
