{
    'name': 'Sales Order Print Adjustment',
    'version': '16.0.1.0.0',
    'category': 'Sales/Sales',
    'summary': 'Penyesuaian nominal DPP, PPN, dan Total khusus untuk cetakan berkas tagihan Sales Order (Invoice/Nota, Kwitansi, Surat Permohonan Pembayaran) tanpa mengubah nilai sistem.',
    'description': """
Sales Order Print Adjustment
============================
Modul ini menambahkan fitur penyesuaian nilai cetak pada Sales Order agar nominal
pada berkas tagihan (Invoice/Nota, Kwitansi, dan Surat Permohonan Pembayaran) dapat
disesuaikan dengan nilai PO/Kontrak Customer tanpa mengubah perhitungan akuntansi,
pajak, ataupun nilai Sales Order di sistem yang sudah berjalan.

Fitur Utama:
- Tab khusus 'Print Adjustment' di sebelah tab 'Other Info' pada form Sales Order.
- Akses dibatasi hanya untuk akun Finance dan Admin.
- Pencatatan riwayat perubahan nominal di Chatter Sales Order (tracking).
- Field editable: Untaxed Amount (DPP), Taxes (PPN), dan Total PO (Cetakan),
  beserta Terbilang otomatis.
- Menu 'Print Adjustment' pada dropdown Print Sales Order yang mencetak 3 berkas
  sekaligus dalam 1 PDF (Invoice/Nota, Kwitansi, Surat Permohonan Pembayaran).
- Wizard opsional di tab Print Adjustment untuk mencetak masing-masing berkas secara terpisah.
    """,
    'author': 'Custom Development',
    'license': 'LGPL-3',
    'depends': [
        'sale',
        'account',
        'mail',
    ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
        'wizard/print_adjustment_wizard_views.xml',
        'report/report_templates_common.xml',
        'report/report_invoice_nota.xml',
        'report/report_kwitansi.xml',
        'report/report_surat_permohonan.xml',
        'report/report_print_adjustment_bundle.xml',
        'report/print_adjustment_reports.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
