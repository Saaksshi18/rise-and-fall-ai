"""
Each contestant is a utility-based AI agent with fixed personality traits
that drive every strategic decision they make throughout the game.
"""
import numpy as np


class Contestant:
    def __init__(self, name: str, idx: int):
        self.name = name
        self.idx  = idx

        # ── Fixed personality traits (seeded once, never change) ────────────
        rng = np.random.default_rng(seed=idx * 17 + 3)   # reproducible per contestant
        self.ambition    = float(np.clip(rng.normal(0.50, 0.20), 0.10, 0.95))
        self.work_ethic  = float(np.clip(rng.normal(0.55, 0.18), 0.10, 0.95))
        self.loyalty     = float(np.clip(rng.normal(0.50, 0.20), 0.10, 0.95))
        self.charisma    = float(np.clip(rng.normal(0.50, 0.20), 0.10, 0.95))
        self.cunning     = float(np.clip(rng.normal(0.50, 0.20), 0.10, 0.95))
        self.greed       = float(np.clip(rng.normal(0.45, 0.22), 0.05, 0.95))

        # ── Dynamic state ────────────────────────────────────────────────────
        self.role        = "Worker"   # "Ruler" | "Worker"
        self.resentment  = 0.0        # 0–1; rises under harsh rulers
        self.influence   = float(np.clip(rng.normal(0.50, 0.15), 0.20, 0.80))
        self.eliminated  = False

        # ── History (one entry per completed round) ──────────────────────────
        self.role_history      : list[str]   = []
        self.influence_history : list[float] = []

    # ── Convenience ──────────────────────────────────────────────────────────
    @property
    def is_ruler(self)  -> bool: return self.role == "Ruler"
    @property
    def is_worker(self) -> bool: return self.role == "Worker"

    # ─────────────────────────────────────────────────────────────────────────
    # AI Decision 1: How hard does a Worker work this round?
    # ─────────────────────────────────────────────────────────────────────────
    def decide_work_effort(self) -> float:
        """
        Utility = work_ethic + ambition_push − resentment_drag + noise

        High ambition  → works hard to stand out and rise
        High resentment → drags effort down (quiet sabotage)
        """
        base   = 0.45 * self.work_ethic + 0.35 * self.ambition
        drag   = 0.30 * self.resentment
        noise  = np.random.uniform(-0.06, 0.06)
        return float(np.clip(base - drag + noise, 0.05, 1.00))

    # ─────────────────────────────────────────────────────────────────────────
    # AI Decision 2: How does a Ruler treat Workers this round?
    # ─────────────────────────────────────────────────────────────────────────
    def decide_ruler_strategy(self) -> str:
        """
        Returns "harsh" | "neutral" | "fair"

        High greed + low loyalty  → harsh (maximise personal gain)
        High charisma + loyalty   → fair  (keep workers motivated)
        """
        harshness = (
            0.40 * self.greed
            + 0.25 * (1.0 - self.loyalty)
            + 0.20 * self.cunning
            - 0.15 * self.charisma
            + np.random.uniform(-0.10, 0.10)
        )
        if harshness > 0.55:
            return "harsh"
        if harshness < 0.35:
            return "fair"
        return "neutral"

    # ─────────────────────────────────────────────────────────────────────────
    # AI Decision 3: Who do I vote for?
    # ─────────────────────────────────────────────────────────────────────────
    def decide_vote(self, candidates: list, alliances) -> int | None:
        """
        Threat score for each candidate:
            threat = influence + role_bonus − loyalty_protection + noise

        Votes for the candidate with the highest perceived threat that
        the voter is least allied with.
        """
        best_target, best_score = None, -999.0
        for c in candidates:
            if c.idx == self.idx:
                continue
            alliance_str     = alliances.matrix[self.idx][c.idx]
            loyalty_shield   = self.loyalty * alliance_str * 0.6
            role_bonus       = 0.18 if c.is_ruler else 0.0
            threat           = (
                c.influence
                + role_bonus
                - loyalty_shield
                + np.random.uniform(-0.12, 0.12)
            )
            if threat > best_score:
                best_score  = threat
                best_target = c.idx
        return best_target

    # ── Bookkeeping ──────────────────────────────────────────────────────────
    def record_round(self, new_influence: float):
        self.role_history.append(self.role)
        self.influence = float(np.clip(new_influence, 0.0, 1.0))
        self.influence_history.append(round(self.influence, 4))

    def add_resentment(self, delta: float):
        self.resentment = float(np.clip(self.resentment + delta, 0.0, 1.0))

    def ease_resentment(self, delta: float):
        self.resentment = float(np.clip(self.resentment - delta, 0.0, 1.0))