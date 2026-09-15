#!/usr/bin/env python3
"""本地预览服务器。

和 python3 -m http.server 一样，只多做一件事：
告诉浏览器「不要缓存」。
这样你改完 css 或 html，普通刷新就能看到新的，
不用每次按 Cmd+Shift+R 强制刷新。

用法：  python3 serve.py        （默认 5173 端口）
        python3 serve.py 8000   （换端口）
"""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(__import__("os").environ.get("PORT", 5173))
    handler = partial(NoCacheHandler, directory=".")
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print("预览地址: http://localhost:%d  （Ctrl+C 停止）" % port)
        httpd.serve_forever()


if __name__ == "__main__":
    main()
