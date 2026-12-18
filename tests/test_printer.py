import socket
import sys
import threading
import types
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).parents[1] / "label_studio"))
# fcntl only exists on Unix; the network path never touches it, so stub it when missing.
try:
    import fcntl  # noqa: F401
except ImportError:
    _fake = types.ModuleType("fcntl")
    _fake.LOCK_EX = 0
    _fake.flock = lambda *a, **k: None
    sys.modules["fcntl"] = _fake

import printer
from printer import NetworkDymoPrinter, PrinterError, build_raster_payload, make_printer

ESC = 0x1B


def _label() -> Image.Image:
    img = Image.new("1", (120, 40), 1)
    for x in range(10, 30):
        img.putpixel((x, 20), 0)
    return img


def test_payload_has_dymo_framing():
    payload = build_raster_payload(_label(), copies=1)
    assert payload.startswith(bytes([ESC] * 156))      # resync run
    assert bytes((ESC, ord("h"))) in payload           # 300 dpi
    assert bytes((ESC, ord("D"))) in payload           # bytes-per-line marker
    assert payload.endswith(bytes((ESC, ord("E"))))    # form feed to the tear-bar


def test_payload_form_feeds_match_copies():
    payload = build_raster_payload(_label(), copies=2)
    # One short feed (G) between the two copies, then the final feed (E).
    assert bytes((ESC, ord("G"))) in payload
    assert payload.endswith(bytes((ESC, ord("E"))))


def test_make_printer_selects_network():
    p = make_printer({"backend": "network", "printer_host": "192.0.2.50", "printer_port": "9100"})
    assert isinstance(p, NetworkDymoPrinter)
    assert p.host == "192.0.2.50" and p.port == 9100


def test_network_sends_the_raster():
    received = bytearray()
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    port = srv.getsockname()[1]

    def serve():
        conn, _ = srv.accept()
        with conn:
            while chunk := conn.recv(4096):
                received.extend(chunk)

    thread = threading.Thread(target=serve, daemon=True)
    thread.start()

    image = _label()
    NetworkDymoPrinter("127.0.0.1", port).print_image(image, copies=1)
    thread.join(timeout=5)
    srv.close()
    assert bytes(received) == build_raster_payload(image, copies=1)


def test_network_needs_an_address():
    with pytest.raises(PrinterError):
        NetworkDymoPrinter("").print_image(_label())


def test_network_unreachable_raises():
    # Nothing listens on this port; connecting must fail cleanly as a PrinterError.
    free = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    free.bind(("127.0.0.1", 0))
    port = free.getsockname()[1]
    free.close()
    with pytest.raises(PrinterError):
        NetworkDymoPrinter("127.0.0.1", port, timeout=2).print_image(_label())
