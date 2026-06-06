from dataclasses import dataclass

@dataclass(frozen=True)
class Model:
    name: str
    capabilities: set[str]
    cost_per_1k: float
    latency_ms: int
    approved_for_sensitive: bool = False

def choose_route(request: dict, models: list[Model]) -> dict:
    required = set(request.get("capabilities", []))
    candidates = [m for m in models if required <= m.capabilities]
    if request.get("sensitive"):
        candidates = [m for m in candidates if m.approved_for_sensitive]
    max_cost = float(request.get("max_cost_per_1k", float("inf")))
    candidates = [m for m in candidates if m.cost_per_1k <= max_cost]
    if not candidates:
        return {"route": "human-review", "reason": "no compliant model"}
    priority = request.get("priority", "cost")
    key = (lambda m: m.latency_ms) if priority == "latency" else (lambda m: m.cost_per_1k)
    model = min(candidates, key=key)
    return {"route": model.name, "reason": f"lowest {priority} compliant model"}
