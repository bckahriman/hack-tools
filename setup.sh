#!/bin/bash

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║          HACK TOOLS SUITE - Setup Script                 ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

echo "[*] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "[-] Python3 is not installed. Please install Python 3.6+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "[+] Python $PYTHON_VERSION found"

echo "[*] Checking pip installation..."
if ! command -v pip3 &> /dev/null; then
    echo "[-] pip3 is not installed. Please install pip3"
    exit 1
fi

echo "[+] pip3 found"
echo ""

echo "[*] Installing requirements..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "[+] All requirements installed successfully!"
else
    echo "[-] Error installing requirements"
    exit 1
fi

echo ""
echo "[*] Making scripts executable..."
chmod +x *.py main.py

echo "[+] Setup completed successfully!"
echo ""
echo "Usage:"
echo "  python3 main.py              # Run main menu"
echo "  python3 port_scanner.py -h   # Show help for port scanner"
echo "  python3 ip_locator.py -h     # Show help for IP locator"
echo ""
