from __future__ import annotations

from typing import Iterable

from .base import EvalContext, Metric, Module, Task
from .utils import deterministic_score


class VBenchStubModule(Module):
    name = "vbench"

    def evaluate(self, task: Task, context: EvalContext) -> Iterable[Metric]:
        metrics = [
            ("motion_smoothness", "0-1"),
            ("aesthetic", "0-1"),
        ]
        for metric_name, scale in metrics:
            score = deterministic_score(context.seed, self.name, metric_name, task.task_id)
            yield Metric(
                module=self.name,
                metric_name=metric_name,
                score=score,
                scale=scale,
                unit=None,
                task_id=task.task_id,
                details={},
            )
