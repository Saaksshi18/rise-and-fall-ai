"""
Task Phase
──────────
Workers collectively perform a task to earn prize money.
Ruler treatment strategy directly impacts Worker morale and output.
"""
import numpy as np
from config import BASE_TASK_PRIZE, MAX_TASK_PRIZE


_HARSHNESS = {"harsh": 1.0, "neutral": 0.0, "fair": -0.4}


def simulate_task(workers: list, rulers: list) -> dict:
    """
    1. Each Ruler AI picks a management strategy (harsh / neutral / fair).
    2. Average harshness builds/eases Worker resentment.
    3. Each Worker AI decides effort (reduced by resentment).
    4. Collective performance → prize earned.
    5. Identify top Worker (most likely to rise).

    Returns dict with all task details for logging & display.
    """
    # ── Ruler strategies ────────────────────────────────────────────────────
    ruler_strategies: dict[str, str] = {}
    for r in rulers:
        ruler_strategies[r.name] = r.decide_ruler_strategy()

    avg_harshness = (
        np.mean([_HARSHNESS[s] for s in ruler_strategies.values()])
        if rulers else 0.0
    )

    # Apply resentment effect to workers
    for w in workers:
        if avg_harshness > 0.5:
            w.add_resentment(0.09)
        elif avg_harshness < -0.1:
            w.ease_resentment(0.06)

    # ── Worker effort decisions ──────────────────────────────────────────────
    worker_efforts: dict[str, float] = {}
    for w in workers:
        worker_efforts[w.name] = w.decide_work_effort()

    if not workers:
        return {
            "prize": 0, "worker_efforts": {},
            "ruler_strategies": ruler_strategies,
            "top_worker": None, "performance": 0.0,
        }

    avg_effort     = float(np.mean(list(worker_efforts.values())))
    task_diff      = float(np.random.uniform(0.30, 0.85))   # random task difficulty
    morale_factor  = 1.0 - 0.35 * max(avg_harshness, 0)     # harshness kills morale
    performance    = float(np.clip(avg_effort * morale_factor / task_diff, 0.0, 1.0))
    prize          = int(BASE_TASK_PRIZE + performance * (MAX_TASK_PRIZE - BASE_TASK_PRIZE))

    # Top worker = highest combined effort × charisma (visible to producers/audience)
    top_worker = max(
        workers,
        key=lambda w: worker_efforts.get(w.name, 0) * 0.65 + w.charisma * 0.35,
    )

    return {
        "prize":           prize,
        "worker_efforts":  worker_efforts,
        "ruler_strategies": ruler_strategies,
        "top_worker":      top_worker,
        "performance":     round(performance, 3),
        "avg_harshness":   round(avg_harshness, 3),
    }