# Adjust Berkas Tagihan (`sale_print_adjustment`) — Odoo 16 Community

Repository ini berisi modul baru **`sale_print_adjustment`** untuk Odoo 16 Community.
Modul ini **100% terpisah** dan **tidak mengubah** modul eksisting (`agi_report`, `agi_surat_permohonan_pembayaran`, `sale`, maupun jurnal akuntansi).

---

## Panduan Instalasi untuk Tim IT (Odoo Live)

> **Catatan Penting Struktur Folder:**
> Folder modul Odoo-nya adalah **`sale_print_adjustment/`** (di dalam repository ini).
> Pastikan yang ditaruh di dalam `addons_path` Odoo adalah folder **`sale_print_adjustment/`** (bukan men-rename foldernya menjadi `adjust-berkas-tagihan`), karena XML ID modul mengacu ke `sale_print_adjustment.*`.

### Opsi A — Salin langsung subfolder `sale_print_adjustment` ke `custom-addons` (Disarankan)
```bash
# 1. Clone ke folder sementara
cd /tmp
git clone https://github.com/agipajak55-git/adjust-berkas-tagihan.git

# 2. Salin folder modul sale_print_adjustment ke direktori custom addons Odoo
# (sesuaikan dengan addons_path di odoo.conf, misal custom-addons/sales_marketing/)
cp -r /tmp/adjust-berkas-tagihan/sale_print_adjustment /path/to/custom-addons/sales_marketing/
```

### Opsi B — Clone repo dan tambahkan ke `addons_path`
Jika ingin tetap terhubung via `git pull`, clone repo ini lalu tambahkan path `/path/to/adjust-berkas-tagihan` ke parameter `addons_path` di `odoo.conf`.

### Langkah Aktivasi di Odoo
1. Restart container / service Odoo 16 agar direktori modul baru terbaca.
2. Login sebagai Administrator dengan **Developer Mode** aktif.
3. Buka **Apps → Update Apps List → Update**.
4. Cari **`sale_print_adjustment`** (*Sales Order Print Adjustment*) dan klik **Activate / Install**.

---

## Ringkasan Fitur
Detail lengkap penggunaan dan struktur teknis tersedia di [sale_print_adjustment/README.md](sale_print_adjustment/README.md).
