#!/usr/bin/env bash
# Prepara o notebook (Kubuntu) para falar com a ODESC pelo USB. Rodar uma vez, com sudo.
#  - instala o dfu-util (pacote oficial do Ubuntu), que grava o programa na placa
#  - libera a porta USB da placa para o usuário logado, só para estes 4 aparelhos
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Rode com sudo: sudo bash $0"; exit 1; }

apt-get install -y dfu-util

cat > /etc/udev/rules.d/60-diy-dd.rules <<'REGRAS'
# Base DD (REPOS/diy-dd): ODESC nos quatro estados possíveis
# 1) programa de fábrica (ODrive)
SUBSYSTEM=="usb", ATTR{idVendor}=="1209", ATTR{idProduct}=="0d3?", TAG+="uaccess"
SUBSYSTEM=="tty", ATTRS{idVendor}=="1209", ATTRS{idProduct}=="0d3?", TAG+="uaccess", ENV{ID_MM_DEVICE_IGNORE}="1"
# 2) modo de gravação (botão BOOT)
SUBSYSTEM=="usb", ATTR{idVendor}=="0483", ATTR{idProduct}=="df11", TAG+="uaccess"
# 3) FFBeast (volante)
KERNEL=="hidraw*", ATTRS{idVendor}=="045b", ATTRS{idProduct}=="59d7", TAG+="uaccess"
# 4) Odrive-Wheel (volante): USB, serial de configuração e HID
SUBSYSTEM=="usb", ATTR{idVendor}=="1209", ATTR{idProduct}=="0d40", TAG+="uaccess"
SUBSYSTEM=="tty", ATTRS{idVendor}=="1209", ATTRS{idProduct}=="0d40", TAG+="uaccess", ENV{ID_MM_DEVICE_IGNORE}="1"
KERNEL=="hidraw*", ATTRS{idVendor}=="1209", ATTRS{idProduct}=="0d40", TAG+="uaccess"
REGRAS
udevadm control --reload-rules
udevadm trigger
echo
echo "Pronto. $(dfu-util --version | head -1)"
