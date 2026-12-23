"""Independent, offline GUI smoke scenarios. No host datasets or port forwarding."""

import hashlib
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess as sp
import sys
import tempfile
import time
from urllib.request import urlopen


def wait_for(marker, seconds=12):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        contents = log.read_text()
        if marker in contents:
            return contents
        if proc.poll() is not None:
            break
        time.sleep(0.03)
    raise RuntimeError(f"missing {marker!r}: {log.read_text()}")


mode = sys.argv[1]
assert mode in ("missing", "ready", "interrupt", "failure")
with tempfile.TemporaryDirectory(dir="/tmp", prefix="btk-check-") as folder:
    os.chdir(folder)
    log = Path("output")
    command = ["blobtoolkit-serve", "--port", "8101", "--api-port", "8102",
               "--host-port", "8103", "--host-api-port", "8104", "Mini"]
    if mode == "missing":
        for path in (None, "Mini", "Mini/meta.json"):
            if path == "Mini":
                Path(path).mkdir()
            if path == "Mini/meta.json":
                Path(path).write_text("{}")
            outcome = sp.run(command, capture_output=True, text=True, timeout=5)
            assert outcome.returncode == 2 and "blobtools create --fasta" in outcome.stderr
            assert "is starting" not in outcome.stderr
        sys.exit(0)
    Path("input.fa").write_text(">one\nACGTACGT\n>two\nACGT\n")
    sp.run(["blobtools", "create", "--fasta", "input.fa", "Mini"], check=True, timeout=20)
    env = os.environ.copy()
    if mode == "failure":
        # Only change PATH in this subprocess. The real Viewer still starts.
        fake = Path("blobtoolkit-api")
        fake.write_text("#!/bin/sh\necho test-failure >&2\nexit 17\n")
        fake.chmod(0o700)
        env["PATH"] = folder + ":" + env["PATH"]
    with log.open("xb") as output:
        proc = sp.Popen(command, stderr=output, stdout=output, env=env)
        try:
            first = wait_for("Internal log:", 3)
            assert "is starting." in first and "http://127.0.0.1:8103/view/Mini/" in first
            assert "ssh -N" in first and "8104:127.0.0.1:8104" in first and "Ctrl-C" in first
            session = Path(re.search(r"Internal log: (.+)", first).group(1)).parent
            if mode == "failure":
                assert proc.wait(timeout=10) == 1
                content = log.read_text()
                assert "api exited (17)" in content and "test-failure" in content
                assert "is ready." not in content
            elif mode == "interrupt":
                assert "is ready." not in first
                proc.send_signal(signal.SIGINT)
                assert proc.wait(timeout=10) == 130 and "is stopping (SIGINT)" in log.read_text()
            else:
                banner = wait_for("is ready.")
                assert banner.index("Internal log:") < banner.index("is ready.")
                assert session.stat().st_mode & 0o777 == 0o700
                with urlopen("http://127.0.0.1:8102/api/v1/dataset/id/Mini", timeout=3) as f:
                    assert json.load(f)["records"] == 2
                with urlopen("http://127.0.0.1:8101/view/Mini/dataset/Mini/snail", timeout=3) as f:
                    assert b"http://127.0.0.1:8104/api/v1" in f.read()
                # An HTML-only probe misses pkg's on-demand extraction.
                asset = "/view/js/npm.babel.38ea1bec670258c56f69.js"
                with urlopen("http://127.0.0.1:8101" + asset, timeout=3) as f:
                    assert hashlib.sha256(f.read()).hexdigest() == (
                        "e4a304591bdee8640b187b13a0f7dea90cc2ebb74b957e429af8f221820c3636"
                    )
                proc.terminate()
                assert proc.wait(timeout=10) == 143 and "is stopping (SIGTERM)" in log.read_text()
            assert "Cleanup incomplete" not in log.read_text()
            assert not os.path.lexists(session)
            for port in (8101, 8102):
                with socket.socket() as sock:
                    assert sock.connect_ex(("127.0.0.1", port)) != 0
            print(log.read_text())
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=8)
