#!/usr/bin/env bash
# โหลดภาพนิ่ง Commons (ตรวจไลเซนส์แล้ว ดู CREDITS.md) — รันบนเครื่องผู้ใช้ (คลาวด์โดน 429)
# ใช้: bash get-commons.sh   (ในโฟลเดอร์ stills/) แล้ว cd ../graphics && python3 build.py เพื่อใส่ภาพลงกราฟิก
set -u
cd "$(dirname "$0")"
UA='AI-Studio-edit/0.1 (educational video)'
[ -f 'S01-george-eastman.jpg' ] || { curl -sfL -A "$UA" -o 'S01-george-eastman.jpg' 'https://upload.wikimedia.org/wikipedia/commons/1/18/George_Eastman_founder_of_Eastman_Kodak_Company.jpg' && echo ok S01 || echo FAIL S01; sleep 2; }
[ -f 'S03-kodak-ad-1891-press-the-button.jpg' ] || { curl -sfL -A "$UA" -o 'S03-kodak-ad-1891-press-the-button.jpg' 'https://upload.wikimedia.org/wikipedia/commons/8/80/%22You_press_the_button%2C_we_do_the_rest%22_%2837249349200%29.jpg' && echo ok S03 || echo FAIL S03; sleep 2; }
[ -f 'S03b-kodak-ad-press-the-button-pd.jpg' ] || { curl -sfL -A "$UA" -o 'S03b-kodak-ad-press-the-button-pd.jpg' 'https://upload.wikimedia.org/wikipedia/commons/8/8e/You_press_the_button%2C_we_do_the_rest_%28Kodak%29.jpg' && echo ok S03b || echo FAIL S03b; sleep 2; }
[ -f 'S04-brownie-1900.jpg' ] || { curl -sfL -A "$UA" -o 'S04-brownie-1900.jpg' 'https://upload.wikimedia.org/wikipedia/commons/a/a2/Brownie_camera_avec_son_viseur.jpg' && echo ok S04 || echo FAIL S04; sleep 2; }
[ -f 'S04b-no1-brownie-iwm.jpg' ] || { curl -sfL -A "$UA" -o 'S04b-no1-brownie-iwm.jpg' 'https://upload.wikimedia.org/wikipedia/commons/3/37/Photography_during_the_First_World_War_MH29845.jpg' && echo ok S04b || echo FAIL S04b; sleep 2; }
[ -f 'S06-sasson-camera.jpg' ] || { curl -sfL -A "$UA" -o 'S06-sasson-camera.jpg' 'https://upload.wikimedia.org/wikipedia/commons/4/47/Kodak_Sasson_BL.jpg' && echo ok S06 || echo FAIL S06; sleep 2; }
[ -f 'S07-steve-sasson.jpg' ] || { curl -sfL -A "$UA" -o 'S07-steve-sasson.jpg' 'https://upload.wikimedia.org/wikipedia/commons/9/95/Steve_sasson.jpg' && echo ok S07 || echo FAIL S07; sleep 2; }
[ -f 'S09-sony-mavica-1981-prototype.jpg' ] || { curl -sfL -A "$UA" -o 'S09-sony-mavica-1981-prototype.jpg' 'https://upload.wikimedia.org/wikipedia/commons/a/a1/Sony_Mavica_1981_prototype_CP%2B_2011.jpg' && echo ok S09 || echo FAIL S09; sleep 2; }
[ -f 'S10-kodak-dcs-system.jpg' ] || { curl -sfL -A "$UA" -o 'S10-kodak-dcs-system.jpg' 'https://upload.wikimedia.org/wikipedia/commons/b/b4/Kodak_DCS_system_and_Nikon_F3_2014_CP%2B.jpg' && echo ok S10 || echo FAIL S10; sleep 2; }
[ -f 'S10b-kodak-dcs-100.jpg' ] || { curl -sfL -A "$UA" -o 'S10b-kodak-dcs-100.jpg' 'https://upload.wikimedia.org/wikipedia/commons/f/f2/Early_digital%21.jpg' && echo ok S10b || echo FAIL S10b; sleep 2; }
[ -f 'S11-kodak-easyshare-cx7300.jpg' ] || { curl -sfL -A "$UA" -o 'S11-kodak-easyshare-cx7300.jpg' 'https://upload.wikimedia.org/wikipedia/commons/d/d1/Kodak_EasyShare_CX7300.jpg' && echo ok S11 || echo FAIL S11; sleep 2; }
[ -f 'S12-iphone-original-docked.jpg' ] || { curl -sfL -A "$UA" -o 'S12-iphone-original-docked.jpg' 'https://upload.wikimedia.org/wikipedia/commons/d/d0/Original_iPhone_docked.jpg' && echo ok S12 || echo FAIL S12; sleep 2; }
[ -f 'S13-kodak-tower.jpg' ] || { curl -sfL -A "$UA" -o 'S13-kodak-tower.jpg' 'https://upload.wikimedia.org/wikipedia/commons/a/a5/Kodak_Tower_Rochester.jpg' && echo ok S13 || echo FAIL S13; sleep 2; }
[ -f 'S14-kodak-express-taipei.jpg' ] || { curl -sfL -A "$UA" -o 'S14-kodak-express-taipei.jpg' 'https://upload.wikimedia.org/wikipedia/commons/7/77/Kodak_Express_Zhongshan_Jinzhou_Shop_20150901.jpg' && echo ok S14 || echo FAIL S14; sleep 2; }
[ -f 'S15-la-coliseum-aerial-1987.jpg' ] || { curl -sfL -A "$UA" -o 'S15-la-coliseum-aerial-1987.jpg' 'https://upload.wikimedia.org/wikipedia/commons/0/07/Aerial_view_of_Los_Angeles_Memorial_Coliseum%2C_1987.jpg' && echo ok S15 || echo FAIL S15; sleep 2; }
[ -f 'S16-fujifilm-hq-tokyo-midtown.jpg' ] || { curl -sfL -A "$UA" -o 'S16-fujifilm-hq-tokyo-midtown.jpg' 'https://upload.wikimedia.org/wikipedia/commons/d/db/FUJIFILM_Corporation_Tokyo_Midtown_headquarter.jpg' && echo ok S16 || echo FAIL S16; sleep 2; }
[ -f 'S17-shigetaka-komori.jpg' ] || { curl -sfL -A "$UA" -o 'S17-shigetaka-komori.jpg' 'https://upload.wikimedia.org/wikipedia/commons/b/b0/Shigetaka_Komori_%282015%29.jpg' && echo ok S17 || echo FAIL S17; sleep 2; }
[ -f 'S18-fujifilm-calneo-xray.jpg' ] || { curl -sfL -A "$UA" -o 'S18-fujifilm-calneo-xray.jpg' 'https://upload.wikimedia.org/wikipedia/commons/d/d5/Fujifilm_DR_Calneo_AQRO.jpg' && echo ok S18 || echo FAIL S18; sleep 2; }
[ -f 'S19-kodak-building-demolition.jpg' ] || { curl -sfL -A "$UA" -o 'S19-kodak-building-demolition.jpg' 'https://upload.wikimedia.org/wikipedia/commons/2/22/Fire_Door_Keep_Closed_%2820477099841%29.jpg' && echo ok S19 || echo FAIL S19; sleep 2; }
[ -f 'S24-gillette-ad-1905.jpg' ] || { curl -sfL -A "$UA" -o 'S24-gillette-ad-1905.jpg' 'https://upload.wikimedia.org/wikipedia/commons/5/5c/Gillette_safety_razor_advert_in_The_Literary_Digest%2C_October_7%2C_1905.jpg' && echo ok S24 || echo FAIL S24; sleep 2; }
[ -f 'S28-rochester-genesee-skyline.jpg' ] || { curl -sfL -A "$UA" -o 'S28-rochester-genesee-skyline.jpg' 'https://upload.wikimedia.org/wikipedia/commons/c/c8/Genesee_River_and_downtown_skyline_from_Ford_Street_bridge%2C_Rochester%2C_New_York_-_20190914.jpg' && echo ok S28 || echo FAIL S28; sleep 2; }
[ -f 'S30-hbs-baker-library.jpg' ] || { curl -sfL -A "$UA" -o 'S30-hbs-baker-library.jpg' 'https://upload.wikimedia.org/wikipedia/commons/5/5e/Baker_Library%2C_Harvard_Business_School%2C_Allston_MA.jpg' && echo ok S30 || echo FAIL S30; sleep 2; }
[ -f 'S05-brownie-ad-1905.jpg' ] || { curl -sfL -A "$UA" -o 'S05-brownie-ad-1905.jpg' 'https://upload.wikimedia.org/wikipedia/commons/c/cc/Brownie_Camera_%281905%29_%28ADVERT_428%29.jpeg' && echo ok S05 || echo FAIL S05; sleep 2; }
[ -f 'S05b-brownie-ad-1904-tacoma.jpg' ] || { curl -sfL -A "$UA" -o 'S05b-brownie-ad-1904-tacoma.jpg' 'https://upload.wikimedia.org/wikipedia/commons/5/57/Kodak_camera_ad_%281904%29.jpg' && echo ok S05b || echo FAIL S05b; sleep 2; }
[ -f 'S02-kodak-1888-ad.jpg' ] || { curl -sfL -A "$UA" -o 'S02-kodak-1888-ad.jpg' 'https://upload.wikimedia.org/wikipedia/commons/3/3b/Kodak_ad_1888.GIF' && echo ok S02 || echo FAIL S02; sleep 2; }
[ -f 'S02b-kodak-1888-ad-de.jpg' ] || { curl -sfL -A "$UA" -o 'S02b-kodak-1888-ad-de.jpg' 'https://upload.wikimedia.org/wikipedia/commons/0/02/Kodak_Handcamera_Anzeige_1888.jpg' && echo ok S02b || echo FAIL S02b; sleep 2; }
[ -f 'S02c-kodak-1888-cutaway.jpg' ] || { curl -sfL -A "$UA" -o 'S02c-kodak-1888-cutaway.jpg' 'https://upload.wikimedia.org/wikipedia/commons/5/5e/Cutaway_front_view_of_first_Kodak_camera.jpg' && echo ok S02c || echo FAIL S02c; sleep 2; }
[ -f 'S19b-kodak-park-from-seneca-park.jpg' ] || { curl -sfL -A "$UA" -o 'S19b-kodak-park-from-seneca-park.jpg' 'https://upload.wikimedia.org/wikipedia/commons/7/74/Kodak_Park_from_Seneca_Park.JPG' && echo ok S19b || echo FAIL S19b; sleep 2; }
[ -f 'S25a-family-kodachrome-1961.jpg' ] || { curl -sfL -A "$UA" -o 'S25a-family-kodachrome-1961.jpg' 'https://upload.wikimedia.org/wikipedia/commons/9/9c/Arizona_Kodacrhome_May_1961_-_mother_father_and_baby.jpg' && echo ok S25a || echo FAIL S25a; sleep 2; }
[ -f 'S25b-family-kodachrome-1962.jpg' ] || { curl -sfL -A "$UA" -o 'S25b-family-kodachrome-1962.jpg' 'https://upload.wikimedia.org/wikipedia/commons/7/71/Moorland_Avenue_Front_Porch_Edina_Minnesota_September_1962_Kodachrome.jpg' && echo ok S25b || echo FAIL S25b; sleep 2; }
[ -f 'S26b-dry-minilabs.jpg' ] || { curl -sfL -A "$UA" -o 'S26b-dry-minilabs.jpg' 'https://upload.wikimedia.org/wikipedia/commons/6/63/Dry_minilabs_in_a_shop_centre.jpg' && echo ok S26b || echo FAIL S26b; sleep 2; }
# ย่อไฟล์ใหญ่ให้ด้านยาว ≤3000px (ต้องมี python3 + Pillow)
python3 -c "import glob;from PIL import Image
for f in glob.glob('S*.jpg'):
  im=Image.open(f)
  if max(im.size)>3000: im.thumbnail((3000,3000)); im.convert('RGB').save(f,quality=88)" 2>/dev/null || true
