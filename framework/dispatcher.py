from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Dict, Iterable, List

from .modules import MODULE_REGISTRY
from .modules.base import EvalContext, Metric, Task


def load_tasks(payload: Dict) -> List[Task]:
    tasks = []
    for item in payload.get("inputs", []):
        tasks.append(
            Task(
                task_id=item["id"],
                prompt=item["prompt"],
                source_video=item.get("source_video"),
                duration_s=item.get("duration_s"),
                resolution=item.get("resolution"),
                fps=item.get("fps"),
                tags=item.get("tags", []),
            )
        )
    return tasks


def run_evaluation(payload: Dict, modules: Iterable[str], seed: int) -> Dict:
    run_id = payload.get("run_id", "run-unknown")
    model = payload.get("model", "model-unknown")
    context = EvalContext(run_id=run_id, model=model, seed=seed)

    module_instances = []
    for name in modules:
        module_cls = MODULE_REGISTRY.get(name)
        if module_cls is None:
            raise ValueError(f"Unknown module: {name}")
        module_instances.append(module_cls())

    metrics: List[Metric] = []
    for task in load_tasks(payload):
        for module in module_instances:
            metrics.extend(list(module.evaluate(task, context)))

    return {
        "run_id": run_id,
        "model": model,
        "seed": seed,
        "metrics": [asdict(metric) for metric in metrics],
    }


def write_results(results: Dict, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{results['run_id']}_results.json"
    output_path.write_text(json.dumps(results, ensure_ascii=False, indent=2))
    return output_path
