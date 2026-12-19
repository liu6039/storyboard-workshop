#!/usr/bin/env python3
"""分镜工坊本地转发代理：解决浏览器直连 OpenCSG 网关被 CORS 拦截的问题。

用法：把本文件与 index.html 放在同一文件夹，运行  python proxy.py
然后浏览器打开 http://127.0.0.1:8765
Key 由页面输入框随请求传来，本脚本只转发、不保存、不打印 Key。
"""
import http.server
import json
import pathlib
import urllib.request
import urllib.error

UPSTREAM = "https://opencsg.com/aigateway/v1/chat/completions"
HERE = pathlib.Path(__file__).resolve().parent


class Handler(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "authorization,content-type")
        self.send_header("Access-Control-Allow-Methods", "POST,GET,OPTIONS")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            data = (HERE / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length)
        auth = self.headers.get("Authorization", "")
        req = urllib.request.Request(
            UPSTREAM,
            data=body,
            headers={"Content-Type": "application/json", "Authorization": auth},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data, status = resp.read(), resp.status
        except urllib.error.HTTPError as e:
            data, status = e.read(), e.code
        except Exception as e:  # 网络错误如实回传，不含 Key
            data = json.dumps({"error": {"message": f"proxy upstream error: {e}"}}).encode()
            status = 502
        self.send_response(status)
        self._cors()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # 只打路径与状态，不打请求头
        print(self.command, self.path)


if __name__ == "__main__":
    print("分镜工坊代理已启动：http://127.0.0.1:8765 （Ctrl+C 停止）")
    http.server.HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
