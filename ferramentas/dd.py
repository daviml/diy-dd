#!/usr/bin/env python3
"""Fala com a ODESC da base DD pelo USB, no Linux, sem instalar pacote Python.

  dd.py achar                       em que estado a placa está
  dd.py odrive info                 programa de fábrica: versão, tensão e erros
  dd.py odrive encoder [segundos]   contagem do encoder ao vivo
  dd.py odrive cru "r vbus_voltage" comando ASCII direto
  dd.py backup                      copia o programa atual (placa em BOOT)
  dd.py gravar                      grava o FFBeast e confere (placa em BOOT)
  dd.py ffb ler                     configuração gravada no FFBeast
  dd.py ffb posicao [segundos]      posição e torque ao vivo
  dd.py ffb config campo=valor ...  muda campos (não salva)
  dd.py ffb salvar                  salva e reinicia a placa

Protocolo do FFBeast: https://ffbeast.github.io/docs/en/wheel_programming.html
"""
import fcntl, glob, hashlib, os, re, select, struct, subprocess, sys, tempfile, termios, time, tty
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HEX = AQUI / "firmware" / "ffbeast-wheel-odrive-RC.26.1.1.hex"
HEX_SHA = "d1a8457f3f59575b0982b5b956e11510ea70dbecd8487e36978d2a8c5b494427"
FLASH = 0x08000000
ESTADOS = {("1209", "0d3"): "odrive", ("1209", "0d40"): "odrive-wheel", ("0483", "df11"): "boot", ("045b", "59d7"): "ffbeast"}


def usb():
    """Lista (estado, vid:pid, nome) das placas conhecidas no USB."""
    achados = []
    for d in glob.glob("/sys/bus/usb/devices/*/idVendor"):
        base = Path(d).parent
        le = lambda n: (base / n).read_text().strip() if (base / n).exists() else ""
        v, p = le("idVendor"), le("idProduct")
        for (ev, ep), nome in ESTADOS.items():
            if v == ev and p.startswith(ep):
                achados.append((nome, f"{v}:{p}", f"{le('manufacturer')} {le('product')}".strip()))
    return achados


def exige(estado):
    if estado not in [a[0] for a in usb()]:
        sys.exit(f"A placa não está no estado '{estado}'. Agora: {usb() or 'nada no USB'}")


# ---------------------------------------------------------------- programa de fábrica (ODrive, ASCII pela serial USB)
class ODrive:
    def __init__(self):
        portas = [t for t in glob.glob("/sys/class/tty/ttyACM*") if self._dono(t)]
        if not portas:
            sys.exit("Porta serial da ODrive não encontrada")
        self.fd = os.open("/dev/" + os.path.basename(portas[0]), os.O_RDWR | os.O_NOCTTY)
        tty.setraw(self.fd)
        termios.tcflush(self.fd, termios.TCIOFLUSH)

    @staticmethod
    def _dono(t):
        p = Path(os.path.realpath(t))
        return any((q / "idVendor").exists() and (q / "idVendor").read_text().strip() == "1209" for q in p.parents)

    def manda(self, cmd, espera=0.5):
        os.write(self.fd, (cmd + "\n").encode())
        out, fim = b"", time.time() + espera
        while time.time() < fim:
            if select.select([self.fd], [], [], 0.05)[0]:
                out += os.read(self.fd, 4096)
                fim = min(fim, time.time() + 0.08)
        return out.decode(errors="replace").strip()

    def le(self, prop):
        return self.manda("r " + prop, 0.3)


def odrive(args):
    exige("odrive")
    o, sub = ODrive(), args[0] if args else "info"
    if sub == "info":
        print(o.manda("i"))
        for p in ("vbus_voltage", "axis0.error", "axis0.motor.error", "axis0.encoder.error", "axis0.current_state",
                  "axis0.encoder.config.cpr", "axis0.encoder.shadow_count", "axis0.motor.config.pole_pairs",
                  "config.brake_resistance", "config.dc_bus_overvoltage_trip_level"):
            print(f"  {p:42} {o.le(p)}")
    elif sub == "encoder":
        t0, dur, ini = time.time(), float(args[1]) if len(args) > 1 else 20, None
        while time.time() - t0 < dur:
            m = re.search(r"-?\d+", o.le("axis0.encoder.shadow_count"))
            if m:
                c = int(m[0]); ini = c if ini is None else ini
                print(f"{time.time()-t0:6.2f}s  contagem {c:8d}  andou {c-ini:+8d}  voltas {(c-ini)/4096:+.3f}", flush=True)
            time.sleep(0.15)
    elif sub == "cru":
        print(o.manda(args[1]))
    else:
        sys.exit(__doc__)


# ---------------------------------------------------------------- gravação (modo BOOT / DFU)
def hex_para_bin(caminho):
    mem, base = {}, 0
    for n, linha in enumerate(Path(caminho).read_text().split(), 1):
        b = bytes.fromhex(linha[1:])
        if linha[0] != ":" or sum(b) & 0xFF:
            raise ValueError(f"linha {n} do hex com erro")
        qtd, end, tipo, dado = b[0], b[1] << 8 | b[2], b[3], b[4:4 + b[0]]
        if tipo == 0:
            for i, x in enumerate(dado):
                mem[base + end + i] = x
        elif tipo == 4:
            base = int.from_bytes(dado, "big") << 16
        elif tipo == 2:
            base = int.from_bytes(dado, "big") << 4
    if min(mem) != FLASH:
        raise ValueError("o hex não começa no início da memória da placa")
    return bytes(mem.get(a, 0xFF) for a in range(FLASH, max(mem) + 1))


def dfu(*a):
    r = subprocess.run(["dfu-util", "-d", "0483:df11", "-a", "0", *a], text=True, capture_output=True)
    return r.returncode, r.stdout + r.stderr


def backup(_=None):
    exige("boot")
    destino = AQUI / "firmware" / f"odesc-original-{datetime.now():%Y%m%d-%H%M%S}.bin"
    cod, saida = dfu("-s", f"{FLASH:#x}:{1024*1024}", "-U", str(destino))
    if cod or not destino.exists() or destino.stat().st_size == 0:
        destino.unlink(missing_ok=True)
        sys.exit("Backup falhou (a placa pode estar protegida contra leitura):\n" + saida[-800:])
    d = destino.read_bytes()
    print(f"Backup: {destino} ({len(d)} bytes, sha256 {hashlib.sha256(d).hexdigest()[:16]}…, {'VAZIO' if set(d) <= {255} else 'com conteúdo'})")


def gravar(_=None):
    exige("boot")
    if hashlib.sha256(HEX.read_bytes()).hexdigest() != HEX_SHA:
        sys.exit("O arquivo do FFBeast não é o que foi conferido. Não vou gravar.")
    img = hex_para_bin(HEX)
    with tempfile.TemporaryDirectory() as t:
        b, v = Path(t) / "ffbeast.bin", Path(t) / "lido.bin"
        b.write_bytes(img)
        cod, saida = dfu("-s", f"{FLASH:#x}:mass-erase:force", "-D", str(b))
        if "File downloaded successfully" not in saida:
            sys.exit(f"Gravação falhou (código {cod}):\n" + saida[-1200:])
        dfu("-s", f"{FLASH:#x}:{len(img)}", "-U", str(v))
        if not v.exists() or v.read_bytes()[:len(img)] != img:
            sys.exit("Gravou, mas a leitura de volta não bateu. Não religue o motor.")
    print(f"FFBeast gravado e conferido byte a byte ({len(img)} bytes). Aperte RESET na placa.")


# ---------------------------------------------------------------- FFBeast (HID, interface 0)
HW = ("<HHBBBBBBBBBBbbB", "cpr i_gain p_gain forca_ligada debug_torque ganho_amp calib_forca calib_vel forca_max "
      "frenagem suaviza buffer_vel sentido_encoder sentido_forca pares_polos".split())
EF = ("<HHHBBBBbBBB", "curso amortece amortece_batente efeito_total mola batente_curso batente_forca dx_sentido "
      "dx_mola dx_constante dx_periodico".split())
# campo -> (número no protocolo, formato)
CAMPOS = dict(dx_sentido=(0, "b"), dx_mola=(1, "B"), dx_constante=(2, "B"), dx_periodico=(3, "B"), efeito_total=(4, "B"),
              curso=(5, "H"), batente_forca=(6, "B"), batente_curso=(7, "B"), amortece=(8, "H"), amortece_batente=(9, "H"),
              forca_ligada=(11, "B"), debug_torque=(12, "B"), ganho_amp=(13, "B"), calib_forca=(15, "B"), calib_vel=(16, "B"),
              forca_max=(17, "B"), frenagem=(18, "B"), suaviza=(19, "B"), buffer_vel=(20, "B"), sentido_encoder=(21, "b"),
              sentido_forca=(22, "b"), pares_polos=(23, "B"), cpr=(24, "H"), p_gain=(25, "B"), i_gain=(26, "H"), mola=(43, "B"))
LIMITE = dict(forca_max=30, calib_forca=20, frenagem=20)   # trava desta ferramenta, para os primeiros testes


def relatorio_campo(campo, valor):
    n, f = CAMPOS[campo]
    return (bytes([0xA3, 0x14, n, 0]) + struct.pack("<" + f, valor)).ljust(65, b"\0")


class FFBeast:
    def __init__(self):
        for h in glob.glob("/sys/class/hidraw/hidraw*"):
            alvo = os.path.realpath(h + "/device")
            if "045B:59D7" in alvo.upper() and re.search(r":1\.0/", alvo):
                self.fd = os.open("/dev/" + os.path.basename(h), os.O_RDWR)
                return
        sys.exit("Interface do FFBeast não encontrada")

    def feature(self, rid):
        buf = bytearray([rid]) + bytearray(64)
        fcntl.ioctl(self.fd, 0xC0004807 | len(buf) << 16, buf)      # HIDIOCGFEATURE
        return bytes(buf[1:])

    def bloco(self, rid, esquema):
        fmt, nomes = esquema
        return dict(zip(nomes, struct.unpack_from(fmt, self.feature(rid))))

    def estado(self, espera=0.5):
        if not select.select([self.fd], [], [], espera)[0]:
            return None
        r = os.read(self.fd, 65)
        *ver, reg, pos, tq = struct.unpack_from("<4BBhh", r, 1)
        return ver, reg, pos, tq

    def comando(self, c):
        os.write(self.fd, bytes([0xA3, c]).ljust(65, b"\0"))


def ffb(args):
    exige("ffbeast")
    w, sub = FFBeast(), args[0] if args else "ler"
    if sub == "ler":
        print("estado:", w.estado())
        print("placa: ", w.bloco(0x21, HW))
        print("efeito:", w.bloco(0x22, EF))
    elif sub == "posicao":
        t0, dur = time.time(), float(args[1]) if len(args) > 1 else 20
        curso, ult = w.bloco(0x22, EF)["curso"], 0
        while time.time() - t0 < dur:
            e = w.estado()
            if e and time.time() - ult > 0.15:
                ult = time.time()
                print(f"{ult-t0:6.2f}s  posição {e[2]/100:+7.2f}%  ({e[2]/10000*curso/2:+7.1f}°)  torque {e[3]/100:+6.1f}%", flush=True)
    elif sub == "config":
        for a in args[1:]:
            campo, _, v = a.partition("=")
            if campo not in CAMPOS:
                sys.exit(f"Campo desconhecido: {campo}. Existem: {', '.join(CAMPOS)}")
            if int(v) > LIMITE.get(campo, 1 << 16):
                sys.exit(f"{campo}={v} passa do limite desta ferramenta ({LIMITE[campo]})")
            os.write(w.fd, relatorio_campo(campo, int(v)))
            time.sleep(0.05)
        print("placa: ", w.bloco(0x21, HW))
        print("efeito:", w.bloco(0x22, EF))
    elif sub == "salvar":
        w.comando(0x02); print("Salvo. A placa reinicia e recalibra.")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("achar", "odrive", "backup", "gravar", "ffb"):
        sys.exit(__doc__)
    if a[0] == "achar":
        nomes = {"odrive-wheel": "Odrive-Wheel"} | dict(odrive="programa de fábrica (ODrive)", boot="modo de gravação (BOOT)", ffbeast="FFBeast")
        print("\n".join(f"{nomes[e]}  [{i}] {n}" for e, i, n in usb()) or "Nenhuma ODESC no USB")
    else:
        dict(odrive=odrive, backup=backup, gravar=gravar, ffb=ffb)[a[0]](a[1:])
