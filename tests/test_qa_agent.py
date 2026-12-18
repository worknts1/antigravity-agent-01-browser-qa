import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import HTTPServer
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sample_app"))
import server  # noqa


class TestQATarget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server.NOTES.clear()
        cls.httpd = HTTPServer(("127.0.0.1", 0), server.Handler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def test_valid_and_invalid_note_flow(self):
        base = f"http://127.0.0.1:{self.port}"
        req = urllib.request.Request(
            f"{base}/api/notes",
            data=json.dumps({"text": "ok"}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)

        req2 = urllib.request.Request(
            f"{base}/api/notes",
            data=json.dumps({"text": "Verify mobile viewport"}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req2) as resp:
            self.assertEqual(resp.status, 201)


if __name__ == "__main__":
    unittest.main()
