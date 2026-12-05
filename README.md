# Muse Register

Alat Web lokal untuk mengotomatisasi proses pendaftaran Muse. Proyek ini secara default tidak berisi akun, kartu bank, proxy, kode undangan, atau kredensial layanan pihak ketiga apa pun; semua itu hanya boleh disimpan di `.env` lokal atau diimpor melalui antarmuka Web.

## Keamanan

Jangan commit hal-hal berikut:

- `.env`, `.card_key`, file database, dan log `data/`
- Akun/password email, OAuth client ID, refresh token, kode otorisasi IMAP
- Nomor kartu bank, masa berlaku, CVV, ZIP, username dan password proxy
- Roxy API Token, Workspace/Project ID, kode undangan
- File email pribadi atau alamat situs asli apa pun

Repositori sudah mengecualikan file-file tersebut melalui `.gitignore`. Jika kredensial pernah ter-commit, segera cabut/rotasi, lalu bersihkan riwayat Git sebelum repositori dipublikasikan.

## Persyaratan Lingkungan

- Windows 10/11
- Python 3.11+
- RoxyBrowser (saat memakai driver `roxy`)
- Sumber pengambilan kode email yang tersedia (Outlook, IMAP, atau Generic API)

## Instalasi

```powershell
git clone <alamat-repositori-anda>
cd muse-register
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Konfigurasi

Edit `.env` lokal, isi minimal sesuai cara pemakaian Anda:

```dotenv
# roxy atau local
REGISTRATION_DRIVER=roxy

# API lokal Roxy; Token dan Workspace ID hanya disimpan di mesin ini
ROXY_API_BASE=http://127.0.0.1:50100
ROXY_API_TOKEN=
ROXY_WORKSPACE_ID=
ROXY_PROJECT_ID=

# Sumber email: outlook / imap / generic_api
EMAIL_SOURCE=outlook
OUTLOOK_API_BASE=

# Proxy opsional; satu per baris, atau isi lewat antarmuka Web
PROXY_POOL=
PROXY_EXTRACT_API=

# Kode undangan opsional
INVITE_CODE=
```

Anda juga bisa mengaturnya setelah aplikasi berjalan, lewat menu "Kolam Email, Kolam Proxy, Kolam Kartu, Browser Sidik Jari" di antarmuka Web. Data asli ditulis ke database lokal dan tidak diunggah otomatis.

## Menjalankan

```powershell
python web.py --host 127.0.0.1 --port 8799
```

Buka http://127.0.0.1:8799/ . Di Windows, Anda juga bisa menjalankan skrip peluncur yang ada di proyek ini.

Saat memakai Roxy, jalankan dulu klien lokal RoxyBrowser, pastikan alamat API dan Token bisa dipakai, lalu di "Browser Sidik Jari" pilih Roxy dan isi Workspace ID.

## Alur Penggunaan

1. Di "Kolam Email", impor email atau konfigurasikan layanan email.
2. Di "Kolam Kartu (opsional)", tambahkan kartu verifikasi usia; nomor kartu dan CVV disimpan terenkripsi di database lokal.
3. Di "Kolam Proxy", isi proxy keluar Amerika Serikat/Kanada (jika alur membutuhkannya).
4. Di "Pendaftaran", pilih mode eksekusi, jumlah pendaftaran, dan jumlah thread pendaftaran, lalu klik mulai pendaftaran.
5. Di "Akun/Tugas", lihat hasil dan log real-time; tugas yang gagal bisa dibuka lognya untuk mencari penyebabnya.

## Port dan Deployment

Secara default hanya mendengarkan `127.0.0.1`, cocok untuk pemakaian lokal. Jika butuh akses dari jaringan lokal (LAN), tentukan alamat listen secara eksplisit dan atur sendiri firewall serta kontrol aksesnya; jangan langsung mengekspos antarmuka admin ke internet publik.

```powershell
python web.py --host 0.0.0.0 --port 8799
```

Untuk deployment produksi, disarankan memakai reverse proxy, autentikasi, dan HTTPS, serta menaruh `.env`, database, dan log di luar direktori repositori atau memastikan semuanya diabaikan (ignored).

## Deploy di Dokploy

Repositori ini sudah dilengkapi `Dockerfile` (Python 3.11-slim, Flask, port `8799`):

1. Di Dokploy, buat Application baru dari repositori fork ini.
2. Atur port aplikasi ke `8799`.
3. Isi environment variable yang dibutuhkan di menu Environment Dokploy (misalnya `REGISTRATION_DRIVER`, `ROXY_API_BASE`, `ROXY_API_TOKEN`, `ROXY_WORKSPACE_ID`, `EMAIL_SOURCE`) — jangan commit `.env` berisi kredensial asli.
4. Deploy, lalu buka domain yang Anda pasang di Dokploy.

Jangan mengekspos aplikasi ini ke publik tanpa autentikasi — antarmuka ini mengelola akun, kartu, dan proxy Anda.

## Publikasi ke GitHub

Sebelum publikasi pertama, periksa:

```powershell
git status --short
git ls-files
```

Pastikan daftar tersebut tidak berisi `.env`, `.card_key`, `muse.sqlite3`, `data/`, file email, atau log, lalu commit dan push:

```powershell
git add .
git commit -m "Initial public code release"
git branch -M main
git remote add origin https://github.com/<nama-pengguna>/<nama-repositori>.git
git push -u origin main
```
