import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("DATABRICKS_APP_PORT", "8000"))


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        base = os.getcwd()
        canary = os.path.join("sub", "vol7_b2_RCE-03_submodule_canary.txt")
        files = []
        for root, dirs, fs in os.walk(base):
            rel = os.path.relpath(root, base)
            if rel.count(os.sep) > 2:
                dirs[:] = []
                continue
            for f in fs:
                files.append(os.path.join(rel, f).replace("\\", "/"))
        data = {
            "marker": "VOL7_B2_RCE03_APP_RAN",
            "uid": os.getuid(),
            "cwd": base,
            "files_sample": sorted(files)[:120],
            "sub_exists": os.path.exists("sub"),
            "sub_listing": sorted(os.listdir("sub")) if os.path.isdir("sub") else None,
            "submodule_canary_exists": os.path.exists(canary),
            "submodule_canary_bytes": open(canary, encoding="utf-8").read().strip() if os.path.exists(canary) else None,
        }
        body = json.dumps(data).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


HTTPServer(("0.0.0.0", PORT), H).serve_forever()