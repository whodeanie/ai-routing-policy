from ai_routing_policy.core import Model, choose_route

MODELS = [
    Model("fast", {"chat"}, 0.2, 80),
    Model("secure", {"chat", "rag"}, 1.2, 250, True),
]

def test_sensitive_routes_to_approved_model():
    assert choose_route({"capabilities": ["chat"], "sensitive": True}, MODELS)["route"] == "secure"

def test_no_compliant_model_routes_to_review():
    assert choose_route({"capabilities": ["vision"], "sensitive": True}, MODELS)["route"] == "human-review"
