import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

EXPECTED_PATH = "/app/e2e-app/pipeline/workflow_builds/e2e-build/extend"
EXPECTED_TOKEN = "e2e-token"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.reply(200, {"status": "ok"})

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != EXPECTED_PATH:
            return self.reply(404, {"error_msg": f"unexpected path {self.path}"})
        if self.headers.get("X-HTTP-BUILD-API-TOKEN") != EXPECTED_TOKEN:
            return self.reply(401, {"error_msg": "unexpected build API token"})

        request = json.loads(body)
        if "generated_workflow" not in request.get("bitrise_yml", ""):
            return self.reply(400, {"error_msg": "bitrise_yml does not contain the generated workflow"})
        if request.get("pipeline_name", "") not in ("", "generated"):
            return self.reply(400, {"error_msg": f"unexpected pipeline_name {request.get('pipeline_name')!r}"})

        self.reply(200, {"workflows": [{"id": "wf-1", "name": "generated_workflow", "depends_on": []}]})

    def reply(self, status, payload):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
