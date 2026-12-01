"""Genera qr.png a partir de la URL publicada.

Uso:
    py -m pip install "qrcode[pil]"
    py make_qr.py https://TU_USUARIO.github.io/NOMBRE_REPO/
"""
import sys

try:
    import qrcode
except ImportError:
    sys.exit('Falta la librería. Ejecuta: py -m pip install "qrcode[pil]"')

if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit("Uso: py make_qr.py https://TU_USUARIO.github.io/NOMBRE_REPO/")

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=14, border=4)
qr.add_data(sys.argv[1])
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save("qr.png")
print("Listo: qr.png generado para", sys.argv[1])
