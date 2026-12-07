"""Servidor estático mínimo para o visualizador da base DD.

Uso: python server.py   ->  http://127.0.0.1:8766/
"""
import functools
import http.server
import os

HOST = "127.0.0.1"
PORT = 8766
PASTA = os.path.dirname(os.path.abspath(__file__))
# STL do volante AMR (repo diy-wheel, submodule irmão): servidos em /amr/ sem copiar os ~33 MB para cá
AMR = os.path.normpath(os.path.join(PASTA, "..", "..", "diy-wheel", "viewer", "models"))


class SemCache(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        caminho = path.split("?", 1)[0].split("#", 1)[0]
        if caminho.startswith("/amr/"):
            from urllib.parse import unquote
            nome = os.path.basename(unquote(caminho[len("/amr/"):]))
            return os.path.join(AMR, nome)
        return super().translate_path(path)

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
