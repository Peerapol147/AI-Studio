# ลบฟ้าซีดหลังเนินออกจากภาพอูฐ (q5778750.jpg) -> hero.png (โปร่งใส) ใช้ซ้อนบนฟ้าดาว
from PIL import Image, ImageFilter, ImageChops
im=Image.open('q5778750.jpg').convert('RGB')
W=1080;H=round(im.height*W/im.width);im=im.resize((W,H),Image.LANCZOS)
hsv=im.convert('HSV');S=hsv.split()[1];V=hsv.split()[2]
s=S.point(lambda v:255 if v<70 else 0);v=V.point(lambda v:255 if v>110 else 0)
m=ImageChops.multiply(s,v)
top=Image.new('L',(W,H),0);top.paste(255,(0,0,W,int(H*0.34)));m=ImageChops.multiply(m,top)  # คีย์เฉพาะ 34% บน (เหนือสันเนิน) กันตาอูฐ/ปากโดนลบ
m=m.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(2.5))
rgba=im.copy();rgba.putalpha(ImageChops.invert(m));rgba.save('hero.png')
