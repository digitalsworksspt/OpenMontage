from __future__ import annotations

import uvicorn

from backlot import __main__ as backlot_cli


def test_serve_uses_host_option(monkeypatch):
    calls = []
    monkeypatch.setattr(uvicorn, "run", lambda *args, **kwargs: calls.append(kwargs))

    result = backlot_cli.main(["serve", "--host", "0.0.0.0", "--port", "4750"])

    assert result == 0
    assert calls[0]["host"] == "0.0.0.0"
    assert calls[0]["port"] == 4750
