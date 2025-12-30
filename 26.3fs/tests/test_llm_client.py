import builtins
import importlib


def test_make_client_monkeypatch(monkeypatch):
    # Monkeypatch google.genai.Client to ensure make_client calls into it
    class DummyClient:
        pass

    class DummyGenAI:
        def __init__(self):
            self.Client = lambda api_key=None: DummyClient()

    # create a fake module structure
    monkeypatch.setitem(builtins.__dict__, "google", None)
    import types as _types
    fake_google = _types.SimpleNamespace()
    fake_genai = _types.SimpleNamespace(Client=lambda api_key=None: DummyClient())
    fake_google.genai = fake_genai
    monkeypatch.setitem(__import__("sys").modules, "google", fake_google)

    # ensure fresh import: remove cached module so monkeypatched 'google' is used
    import sys as _sys
    if "services.llm_client" in _sys.modules:
        del _sys.modules["services.llm_client"]
    # import the target module after monkeypatching
    lc = importlib.import_module("services.llm_client")
    c = lc.make_client(api_key="test-key")
    assert isinstance(c, DummyClient)


def test_generate_stream_mock():
    lc = importlib.import_module("services.llm_client")
    client = lc.MockClient(["first", "second"])
    texts = [chunk.text for chunk in lc.generate_content_stream(client, model=None, contents=None, config=None)]
    assert texts == ["first", "second"]
