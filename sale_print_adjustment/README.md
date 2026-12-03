# Sales Order Print Adjustment (Odoo 16 Community - AGI)

Modul ini menambahkan fitur penyesuaian nominal cetak berkas tagihan pada **Sales Order** (`sale.order`) tanpa mengubah perhitungan Sales Order, pajak, maupun jurnal akuntansi yang sudah berjalan.

## Fitur Utama
1. **Tab `Print Adjustment` di Form Sales Order** (tepat di sebelah tab `Other Info`):
   - Hanya dapat dilihat dan diubah oleh akun **Finance** (`account.group_account_invoice`, `account.group_account_manager`) dan **Admin** (`base.group_system`).
   - Field editable: `Gunakan Nominal Print Adjustment`, `Untaxed Amount (Cetakan)`, `Taxes (Cetakan)`, `Total PO (Cetakan)`, dan `Catatan Penyesuaian`.
   - Penyesuaian opsional per baris produk (`print_line_ids`): edit satuan/total khusus cetakan Nota dan Kwitansi per baris, plus tombol **`Rapikan Pembulatan Baris`** (otomatis merapikan angka pembulatan ±Rp 1–5 seperti `2.500.001 → 2.500.000`) dan **`Hitung Total PO dari Baris`**.
   - Menghitung otomatis `Selisih dari Nilai SO` dan `Terbilang (Cetakan)`.
   - Perubahan header maupun baris tercatat otomatis di **Chatter** serta dijaga dengan `AccessError` pada `create()` / `write()`.
2. **Menu `Print > Print Adjustment` pada Sales Order**:
   - Menambahkan **1 menu** `Print Adjustment` tanpa menghilangkan menu `Print` yang sudah ada.
   - 1 klik mencetak **3 berkas sekaligus** dalam 1 PDF dengan format layout, margin kop surat *pre-printed*, daftar rekening bank, serta field custom AGI (`tanggal_print`, `who_sign`, `dasar_pekerjaan`, `nomor_dasar_pekerjaan`, `tgl_dasar_pekerjaan`, `jenis_pekerjaan`, `lampirkan_faktur_pajak`, `opsi_penerima`):
     1. **Invoice / Nota (Cetak SO)** (`INV/<Tahun>/<SO>`)
     2. **Kwitansi** (`KW/<Tahun>/<SO>`)
     3. **Surat Permohonan Pembayaran** (`<SO>/Perm.Bayar-FA/AGI/<Bulan Romawi>/<Tahun>`)
3. **Tombol `Preview & Cetak Satuan`** di tab `Print Adjustment`:
   - Membuka wizard pop-up untuk preview nominal atau mencetak salah satu berkas saja secara terpisah.
