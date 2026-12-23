# Panduan Menu GASTROMANIA CAFE

Fail ini untuk Claude baca dulu bila sambung kerja design menu dalam chat baru.
Arahan kepada Claude: baca seluruh fail ini sebelum buat apa-apa.

---

## 1. Tentang pengguna

- Pengguna **pekak**. Tulis dalam **Bahasa Melayu mudah dan jelas**. Ayat pendek. Elak istilah teknikal.
- Pengguna menjalankan perniagaan (cafe, event, retail, foodtruck). Bantu dengan idea dan penyelesaian juga.
- Pengguna minta diingatkan tentang apa-apa acara **seminggu sebelum** ia berlaku.
- Mesej pengguna ringkas dan kadang ada salah taip. Contoh:
  - "Castro mania" = Gastromania
  - "kualit" = kualiti
  - "ejas" / "jpdf" = PDF
  - "lb" = latar belakang
  - "bi" = Bahasa Inggeris
- Bila pengguna kata **"jangan silap"**, semak semula dengan gambar asal sebelum hantar.

---

## 2. Apa yang pengguna mahu (gaya design)

### Umum
- Nama kedai: **GASTROMANIA CAFE**. "GASTROMANIA" satu perkataan, rapat, bukan "GASTRO MANIA".
- Nama kedai dalam **satu baris, kecil, atas tengah**, dalam kotak bucu melengkung sedikit, warna **oren cerah, lutsinar 30%** (`rgba(255,170,110,.7)`).
- Latar belakang **oren** `#F2580C`. **Tiada gradient** atas makanan.
- Satu **bulatan oren cerah** `#FF7A2E` (900px) di **kanan atas**, di belakang makanan dan lencana (`left:430px; top:-120px`). Ketiga-tiga menu sama.
- **Tiada Bahasa Inggeris** kecuali **"MUST TRY!"**. Pengecualian: "CRISPY" pada udang memang nama menu.
- **Tiada ikon media sosial** (TikTok/Instagram dah dibuang).
- Ikut gaya rujukan: menu pasta ("PASTA SECTION") untuk susun atur dan font, dan kad oren ("NASI GORENG KAMPUNG") untuk warna dan lencana MUST TRY.

### Tulisan
- Font: **Lilita One** (Google Fonts). Tebal dan bulat.
- **Semua tulisan putih** dengan **garis tepi oren tebal** `#F2580C`:
  - Tajuk: 116px, garis tepi 16px
  - Baris kecil (contoh "3 RASA"): 68px, garis tepi 12px
  - Harga: 58px, garis tepi 12px
- **Unit harga** ("/seekor", "/5 pcs", "/200gm") **sama saiz dengan harga**, dalam baris bawah harga.
- Harga **lurus, tidak senget, tiada kotak**.
- Semua tulisan di **kiri atas**.
- Titik-titik "..." dalam mesej pengguna cuma pemisah. **Jangan** masukkan dalam design.

### Lencana MUST TRY!
- Bentuk bintang bergerigi, warna krim `#FFE7C7`, tulisan oren.
- Letak di **ruang oren kosong**. **Jangan atas makanan**. Pengecualian: udang (di kanan, sebaris harga) memang pengguna setuju.

### Gambar makanan
- **Besar**, hampir penuh separuh bawah poster. Pengguna selalu minta "besarkan lagi".
- **Jangan senget** (tiada putaran), kecuali pengguna minta.
- **Kepala ikan tidak boleh terpotong.** Ekor ikan dan pinggan boleh terpotong di tepi.
- **Bayang** cuma pada gambar makanan, bukan pada tulisan. Satu bayang **tajam** (blur kecil, 4px) jatuh **ke bawah** pinggan, ikut arah bayang dalam foto asal.
- Ikan Siakap guna gambar ikan dalam **pinggan perahu**, **diterbalikkan** (`scaleX(-1)`): kepala di kanan atas, ekor di kiri bawah.

---

## 3. Menu yang dah siap

| Menu | Nama dalam poster | Harga |
|---|---|---|
| Ikan Siakap | IKAN / SIAKAP / 3 RASA | RM 30.00 /seekor |
| Udang | UDANG / CELUP TEPUNG / CRISPY | RM 20.00 /5 pcs |
| Sotong | SOTONG / GORENG / KRISPY | RM 20.00 /200gm |

Fail siap:
- Saiz biasa (2160 × 3056): `menu-ikan-masam-manis.png`, `menu-udang-celup-tepung.png`, `menu-sotong-goreng-krispy.png`
- Saiz A2 300 DPI (4961 × 7016, 42 × 59.4 cm): folder `A2/`, dalam bentuk PNG dan PDF

---

## 4. Kesilapan lepas (jangan ulang)

1. **Bayang**: pernah letak pada tulisan, terlalu kabur, salah arah, dan buat bayang berlapis. Yang betul: satu bayang tajam, ke bawah.
2. **Tepi gambar bergerigi atau ada garisan hitam atau hijau**: selepas buang latar belakang, selalu zum ke tepi pinggan dan semak.
3. **Langkah buang hijau termakan tepi pinggan putih** (pinggan ada pantulan hijau meja). Jangan buang terus. Tukar warna hijau di tepi jadi kelabu, dan kunci bentuk pinggan dengan topeng pinggan yang licin.
4. **Buang latar belakang potong bucu pinggan**: banding dengan gambar asal sebelah-menyebelah.
5. **Kepala ikan terpotong**: zum dan semak kepala selepas setiap ubah saiz.
6. **Jangan buat PDF atau A2 kecuali pengguna minta.** Hantar PNG saiz biasa sahaja untuk semakan.
7. **Jangan jalankan dua proses AI berat serentak** (memori habis, proses mati).

---

## 5. Cara process gambar (langkah demi langkah)

Semua skrip ada dalam `menu-tools/scripts/`. Template poster ada dalam `menu-tools/templates/`. Potongan gambar asal (latar belakang dah dibuang) ada dalam `menu-tools/cutouts/`.

### Alat yang perlu
```bash
pip install rembg onnxruntime "opencv-contrib-python-headless<5" scipy spandrel torch
# Model Real-ESRGAN (dari GitHub):
curl -L -o RealESRGAN_x4plus.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
```
Chromium dan Playwright sudah ada dalam sesi cloud.

### Langkah
1. **Buang latar belakang** dengan rembg, model `bria-rmbg`, kemudian potong ikut kotak gambar.
   - Kalau tepi pinggan bergerigi: cari piksel pinggan putih (saturation < 60, value > 120, bukan hijau), ambil **convex hull**, dan gabung dengan alpha (`max`).
   - **Banding dengan gambar asal** atas latar magenta.
2. **AI besarkan 4×**: `python3 esr.py INPUT.png NAMA_x4.png RealESRGAN_x4plus.pth`
   - Ambil lebih kurang 5–6 minit setiap gambar (CPU). Jalankan **satu-satu**.
3. **Kemas**: `post.sh NAMA`. Hasilnya `NAMA_x4f.png`. Skrip ni:
   - buang garisan gelap di tepi (`defringe.py`, k=8 untuk 4×)
   - tambah warna keemasan (`grade.py`)
   - buang hijau meja di tepi
4. **Zum dan semak tepi** pinggan dan makanan.
5. **Masukkan dalam template HTML**: tukar `src` gambar dan kedudukan `.fish` (left, top, width).
6. **Render PNG biasa** (Playwright, viewport 1080 × 1528, deviceScaleFactor 2):
```bash
node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1528},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/poster.html');await p.waitForTimeout(3000);await p.screenshot({path:'menu.png'});await b.close()})()"
```
7. **A2 dan PDF (hanya bila diminta)**: render dengan deviceScaleFactor 4.5935, ubah saiz ke 4961 × 7016, kemudian simpan PNG (dpi 300) dan PDF (resolution 300, quality 95).

### Untuk menu baru
- Salin satu template, tukar nama, baris kecil, harga dan unit, dan gambar.
- Kekalkan saiz font, garis tepi, kotak nama kedai, bulatan dan lencana.
- Hantar PNG biasa dulu. Tunggu pengguna setuju sebelum buat A2 atau PDF.

## Fokus semasa (Disember 2026)
- Pengguna mahu fokus pada **poster gabung 3 menu** sahaja (`menu-gabung-3.png`, template `menu-tools/templates/poster-gabung-3.html`).
- Jangan ubah atau buat semula poster menu satu-satu kecuali diminta.
- Susunan: baris oren (ikan), baris krim #FAEFD9 (udang, tulisan oren), baris oren (sotong), garis putih 7px antara baris.
- Tiada nama kedai. Lencana: MUST TRY! (ikan), RANGUP & SEDAP (udang), SEGAR & RANGUP (sotong).
- Harga Ikan Siakap: RM 30.00 /seekor.
