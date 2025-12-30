"""Light wrapper around google.genai client with a small mock for tests.

Provides:
- `make_client(api_key=None)` -> genai.Client
- `generate_content_stream(client, model, contents, config)` -> generator of chunks with `.text`
- `MockClient` for unit tests and local CI without network.
"""
import os
from typing import Iterable, Generator

import sys as _sys
try:
    from google import genai
    from google.genai import types
except Exception:  # pragma: no cover - in tests we monkeypatch or use MockClient
    # attempt to read a fake `google` package from sys.modules (tests may inject it)
    _google_mod = _sys.modules.get("google")
    if _google_mod is not None:
        genai = getattr(_google_mod, "genai", None)
        types = getattr(genai, "types", None) if genai is not None else None
    else:
        genai = None
        types = None


def make_client(api_key: str | None = None):
    """Create a genai.Client using `GEMINI_API_KEY` if not provided.

    In tests you can monkeypatch `google.genai.Client` to return a fake.
    """
    key = api_key or os.environ.get("GEMINI_API_KEY")
    if genai is None:
        raise RuntimeError("google.genai not available in this environment")
    return genai.Client(api_key=key)


def generate_content_stream(client, model: str, contents: Iterable, config) -> Generator:
    """Yield streaming chunks from the client's `models.generate_content_stream`.

    This wrapper keeps the call site isolated for easier mocking in tests.
    """
    # real client provides `client.models.generate_content_stream(...)`
    stream = client.models.generate_content_stream(model=model, contents=contents, config=config)
    for chunk in stream:
        yield chunk


class _MockChunk:
    def __init__(self, text: str):
        self.text = text


class MockClient:
    """A tiny mock client that exposes `models.generate_content_stream` for tests.

    Usage in tests:
        client = MockClient(["hello world"])  # list of text chunks
        for chunk in generate_content_stream(client, model=None, contents=None, config=None):
            print(chunk.text)
    """

    class _models:
        def __init__(self, chunks):
            self._chunks = chunks

        def generate_content_stream(self, model=None, contents=None, config=None):
            for text in self._chunks:
                yield _MockChunk(text)

    def __init__(self, chunks=None):
        if chunks is None:
            chunks = ["Mock response chunk 1", "Mock response chunk 2"]
        self.models = self._models(chunks)


__all__ = ["make_client", "generate_content_stream", "MockClient"]
