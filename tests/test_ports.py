import json
import socket
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "label_studio"))
import app
import ha
import print_server


def test_web_port_comes_from_the_supervisor(monkeypatch):
    replies = iter([ValueError("not ready"), {"data": {"ingress_port": 0}}, {"data": {"ingress_port": 62123}}])

    def request(path):
        assert path == "/addons/self/info"
        reply = next(replies)
        if isinstance(reply, Exception):
            raise reply
        return json.dumps(reply).encode()

    monkeypatch.setattr(ha, "_request", request)
    monkeypatch.setattr(ha.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(ha, "supervisor_token", lambda: "token")
    assert app._web_port() == 62123


def test_web_port_is_never_guessed_inside_home_assistant(monkeypatch):
    monkeypatch.setattr(ha, "_request", lambda path: b"{}")
    monkeypatch.setattr(ha.time, "sleep", lambda seconds: None)
    with pytest.raises(RuntimeError):
        ha.ingress_port(attempts=2)


def test_share_port_is_read_from_the_configuration(tmp_path, monkeypatch):
    monkeypatch.setattr(app, "DATA_DIR", tmp_path)
    assert app._share_port() == 631
    (tmp_path / "options.json").write_text(json.dumps({"share_port": 6310}))
    assert app._share_port() == 6310


def test_a_port_in_use_is_explained():
    with socket.socket() as other:
        other.bind(("0.0.0.0", 0))
        other.listen()
        port = other.getsockname()[1]
        server = print_server.PrintServer()
        server.start("/dev/usb/lp0", ["11354"], "11354", port)
        assert f"port {port} cannot be used" in server.status["error"] and not server.running
    print_server.check_port(port)  # free again


def test_shared_address_uses_the_port(tmp_path, monkeypatch):
    monkeypatch.setattr(print_server, "_run", lambda *args, **kw: None)
    monkeypatch.setattr(print_server, "_choose_driver", lambda model: "driver")
    monkeypatch.setattr(print_server, "ORIGINAL_PPD", tmp_path / "ppd")
    monkeypatch.setattr(print_server, "apply_label_sizes", lambda *args: [])
    monkeypatch.setattr(print_server.Path, "read_text", lambda self, **kw: "")
    assert ":6310/printers/DYMO" in print_server.create_queue("/dev/usb/lp0", [], "", 6310)["uri"]
