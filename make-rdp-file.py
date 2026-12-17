#!/usr/bin/env python3
"""Double-click wali .rdp file banao.

Example:
    python make-rdp-file.py --address 100.100.100.100:3389
    python make-rdp-file.py --address 100.100.100.100 --user RDP

Password file me save NAHI hota - connect karte time Windows puchega.
"""
import argparse
import sys
from pathlib import Path


def build_rdp(address: str, user: str) -> str:
    if ":" not in address:
        address = f"{address}:3389"
    lines = [
        "screen mode id:i:2",
        "use multimon:i:0",
        "desktopwidth:i:1920",
        "desktopheight:i:1080",
        "session bpp:i:32",
        f"full address:s:{address}",
        f"username:s:{user}",
        "prompt for credentials:i:1",
        "authentication level:i:0",
        "enablecredsspsupport:i:0",
        "redirectclipboard:i:1",
        "redirectprinters:i:0",
        "redirectcomports:i:0",
        "redirectsmartcards:i:0",
        "audiomode:i:2",
        "signscope:s:",
    ]
    return "\r\n".join(lines) + "\r\n"


def main() -> int:
    p = argparse.ArgumentParser(description="Windows RDP shortcut (.rdp file) banao")
    p.add_argument("--address", required=True,
                   help="Tailscale IP, jaise 100.100.100.100 ya 100.100.100.100:3389")
    p.add_argument("--user", default="RDP", help="Username (default: RDP)")
    p.add_argument("--out", default="windows-rdp.rdp", help="Output file (default: windows-rdp.rdp)")
    args = p.parse_args()

    if not args.address.strip():
        print("ERROR: --address khaali hai", file=sys.stderr)
        return 1

    out = Path(args.out)
    out.write_text(build_rdp(args.address.strip(), args.user.strip()), encoding="utf-8")
    print(f"[OK] File ban gayi: {out.resolve()}")
    print("Ab us par double-click karo aur connect karo. "
          "Yaad rakho: pehle apne device par Tailscale ON hona chahiye.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
