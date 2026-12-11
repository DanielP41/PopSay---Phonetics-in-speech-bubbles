"""Prueba en Windows real: el portapapeles vuelve intacto después de que PopSay copia una selección.

Carga texto, texto con formato (HTML), una imagen, un dibujo vectorial (EMF) y un archivo,
lo pisa como lo hace Ctrl+C y verifica que restore_clipboard() devuelva todo igual.
Uso: python tools/check_clipboard_win.py
"""

import ctypes
import struct
import sys
from ctypes import wintypes as W
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "desktop"))
from popsay import winsys  # noqa: E402

if not winsys.IS_WIN:
    sys.exit("Esta prueba necesita Windows.")

user32, gdi32 = winsys.user32, winsys.gdi32
CF_DIB, CF_HDROP = 8, 15
gdi32.CreateEnhMetaFileW.argtypes = [W.HDC, W.LPCWSTR, ctypes.c_void_p, W.LPCWSTR]
gdi32.CreateEnhMetaFileW.restype = W.HDC
gdi32.Rectangle.argtypes = [W.HDC, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int]
gdi32.CloseEnhMetaFile.argtypes = [W.HDC]
gdi32.CloseEnhMetaFile.restype = W.HANDLE


def emf_bytes() -> bytes:
    dc = gdi32.CreateEnhMetaFileW(None, None, None, None)
    gdi32.Rectangle(dc, 10, 10, 200, 120)
    h = gdi32.CloseEnhMetaFile(dc)
    n = gdi32.GetEnhMetaFileBits(h, 0, None)
    buf = ctypes.create_string_buffer(n)
    gdi32.GetEnhMetaFileBits(h, n, buf)
    gdi32.DeleteEnhMetaFile(h)
    return buf.raw


def dib_bytes() -> bytes:
    header = struct.pack("<IiiHHIIiiII", 40, 2, 2, 1, 24, 0, 16, 0, 0, 0, 0)
    pixels = bytes([0, 0, 255, 0, 255, 0, 0, 0]) + bytes([255, 0, 0, 255, 255, 255, 0, 0])
    return header + pixels


def hdrop_bytes(path: str) -> bytes:
    files = (path + "\0\0").encode("utf-16-le")
    return struct.pack("<IiiII", 20, 0, 0, 0, 1) + files


html = user32.RegisterClipboardFormatW("HTML Format")
original = {
    winsys.CF_UNICODETEXT: "Texto que el usuario tenía copiado\0".encode("utf-16-le"),
    html: b"Version:0.9\r\nStartHTML:0\r\nEndHTML:0\r\n<b>negrita</b>\0",
    CF_DIB: dib_bytes(),
    winsys.CF_ENHMETAFILE: emf_bytes(),
    CF_HDROP: hdrop_bytes(r"C:\Windows\notepad.exe"),
}

failures = []
assert winsys.restore_clipboard(list(original.items())), "no pude cargar el portapapeles de prueba"
saved = winsys.snapshot_clipboard()
assert saved is not None, "no pude leer el portapapeles"
print("formatos guardados:", sorted(f for f, _ in saved))

winsys.set_clipboard_text("lo que copió Ctrl+C")
assert winsys.get_clipboard_text() == "lo que copió Ctrl+C"

if not winsys.restore_clipboard(saved):
    failures.append("restore_clipboard devolvió False")
after = dict(winsys.snapshot_clipboard() or [])
for fmt, data in original.items():
    got = after.get(fmt)
    if fmt == winsys.CF_ENHMETAFILE:
        same = got is not None and len(got) == len(data)
    else:
        same = got is not None and got[: len(data)] == data  # GlobalSize puede redondear hacia arriba
    print(f"  formato {fmt}: {'OK' if same else 'DISTINTO'}")
    if not same:
        failures.append(f"formato {fmt}")
if winsys.get_clipboard_text() != "Texto que el usuario tenía copiado":
    failures.append("el texto no volvió")

winsys.restore_clipboard([])
assert winsys.snapshot_clipboard() == [], "vaciar el portapapeles no funcionó"
print("vacío -> vacío: OK")

print("FALLÓ: " + ", ".join(failures) if failures else "OK")
sys.exit(1 if failures else 0)
