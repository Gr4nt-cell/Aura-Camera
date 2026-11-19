# Aura Camera (private port of the phone's camera app)

Private, personal build for a Xiaomi 17 Pro Max. The camera APK itself is not stored here
(200 MB, and it is the phone vendor's software); these scripts rebuild Aura Camera from your copy.

## What the build changes
- Package `com.gr4nt.camera`, label **Aura Camera**, own icon; provider and permission names renamed so it installs beside the stock camera
- Leica and Xiaomi names removed from on-screen text; watermark off by default
- Exposure −1 EV (in the camera's own step size), dynamic frame rate off, Super steady on in video
- Stabilisation on in Pro/Cinemaster video, True colour video on, HDR video where EIS stays on
- Video bitrate ×1.5 (max 160 Mbps), JPEG quality 100, portrait blur starts at f/2.8

## Rebuild
```sh
java -jar apktool.jar d -f MiuiCamera.apk -o full
mkdir -p full/smali_classes8/com/gr4nt && cp smali/Craft.smali full/smali_classes8/com/gr4nt/
(cd full && python3 ../patch.py && python3 ../patch2.py && python3 ../patch3.py && python3 ../rename.py)
mkdir -p full/res/mipmap-anydpi-v26 && cp res/fmm.xml full/res/mipmap-anydpi-v26/ && cp res/aura_ic_*.xml full/res/drawable/
java -jar apktool.jar b full -o aura-unsigned.apk
zipalign -P 16 -f 4 aura-unsigned.apk aligned.apk && apksigner sign --ks your.jks --out AuraCamera.apk aligned.apk
```
Runs only on Xiaomi HyperOS phones (it needs HyperOS system libraries).
