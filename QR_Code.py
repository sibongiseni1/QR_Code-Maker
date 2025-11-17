import qrcode
from PIL import Image

data = "https://facebook.com"

qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(data)
qr.make(fit=True)
image = qr.make_image(fill="Black", back_color="White")

image.save("QR_Code.png")
Image.open("QR_code.png")