import sys, os, qrcode
BASE_URL=sys.argv[1].rstrip('/') if len(sys.argv)>1 else None
if not BASE_URL:
 print("Pakai: python generate_qr.py https://alamat-website-kamu")
 raise SystemExit(1)
os.makedirs("qr-codes",exist_ok=True)
for slug,name in [("lab1","QR_Lab_01_Listrik_Statis.png"),("lab2","QR_Lab_02_Gauss_Potensial.png"),("lab3","QR_Lab_03_Kapasitor.png")]:
 url=f"{BASE_URL}/{slug}.html"
 img=qrcode.make(url);img.save(os.path.join("qr-codes",name))
 print(name,"->",url)
