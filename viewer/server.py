"""Servidor estático mínimo para o visualizador da base DD.

Uso: python server.py   ->  http://127.0.0.1:8766/
"""
import functools
import http.server
import os

HOST = "127.0.0.1"
PORT = 8766
PASTA = os.path.dirname(os.path.abspath(__file__))


class SemCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    handler = functools.partial(SemCache, directory=PASTA)
    with http.server.ThreadingHTTPServer((HOST, PORT), handler) as srv:
        print(f"Servindo {PASTA} em http://{HOST}:{PORT}/  (Ctrl+C para parar)")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
