from .core import Model, choose_route

def main():
    models = [Model("fast", {"chat"}, .2, 80), Model("secure", {"chat", "rag"}, 1.2, 250, True)]
    print(choose_route({"capabilities": ["chat"], "sensitive": True}, models))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
