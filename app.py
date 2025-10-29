import csv
from pathlib import Path
from tracker.mahasiswa import Mahasiswa
from tracker.rekap_kelas import RekapKelas
from tracker.report import build_markdown_report, save_text


# =====================================================
# Fungsi bantu untuk membaca CSV dengan aman
# =====================================================
def load_csv(path):
    """
    Membaca CSV dan membersihkan karakter BOM, spasi, serta huruf besar.
    """
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        data = []
        for row in reader:
            # Normalisasi key (huruf kecil & tanpa spasi)
            clean = {k.strip().lower(): v.strip() for k, v in row.items() if k}
            data.append(clean)
        return data


# =====================================================
# Fungsi memuat data dari attendance.csv dan grades.csv
# =====================================================
def bootstrap_from_csv(rekap, att_path, grd_path):
    """
    Membaca data mahasiswa dan nilai dari dua file CSV:
    - attendance.csv (berisi week1-week5)
    - grades.csv (berisi quiz, assignment, mid, final)
    """
    att = load_csv(att_path)
    grd = load_csv(grd_path)

    # Tambahkan mahasiswa dari attendance.csv
    for row in att:
        nim = row["student_id"]
        nama = row["name"]

        # Tambah mahasiswa ke sistem
        rekap.tambah_mahasiswa(nim, nama)

        # Hitung persentase kehadiran dari week1–week5
        weeks = [k for k in row.keys() if k.startswith("week")]
        hadir = sum(int(row[w]) for w in weeks if row[w].isdigit())
        total = len(weeks)
        persen = round((hadir / total) * 100, 2) if total > 0 else 0
        rekap.set_hadir(nim, persen)

    # Isi nilai dari grades.csv
    by_nim = {g["student_id"]: g for g in grd}
    for nim in rekap.data.keys():
        g = by_nim.get(nim)
        if g:
            quiz = float(g.get("quiz", 0) or 0)
            tugas = float(g.get("assignment", 0) or 0)
            uts = float(g.get("mid", 0) or 0)
            uas = float(g.get("final", 0) or 0)
            rekap.set_penilaian(nim, quiz, tugas, uts, uas)


# =====================================================
# Fungsi untuk menampilkan rekap ke terminal
# =====================================================
def tampilkan_rekap(records):
    print("\nNIM        | Nama   | Hadir% | Nilai Akhir | Predikat")
    print("------------------------------------------------------")
    for r in records:
        print("{:<10} | {:<6} | {:>6.2f} | {:>11.2f} | {:>8}".format(
            r["nim"], r["nama"], r["hadir"], r["akhir"], r["predikat"]
        ))
    print()


# =====================================================
# Menu utama aplikasi
# =====================================================
def menu():
    rekap = RekapKelas()
    data_dir = Path("data")
    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)

    while True:
        print("\n=== Student Performance Tracker ===")
        print("1) Muat data dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Simpan laporan Markdown")
        print("7) Keluar")

        pilih = input("Pilih: ").strip()

        try:
            if pilih == "1":
                bootstrap_from_csv(
                    rekap,
                    data_dir / "attendance.csv",
                    data_dir / "grades.csv"
                )
                print("✅ Data berhasil dimuat dari CSV.")

            elif pilih == "2":
                nim = input("Masukkan NIM: ").strip()
                nama = input("Masukkan Nama: ").strip()
                rekap.tambah_mahasiswa(nim, nama)
                print("✅ Mahasiswa berhasil ditambahkan.")

            elif pilih == "3":
                nim = input("NIM: ").strip()
                hadir = float(input("Persentase Hadir (%): ").strip())
                rekap.set_hadir(nim, hadir)
                print("✅ Kehadiran diperbarui.")

            elif pilih == "4":
                nim = input("NIM: ").strip()
                q = float(input("Quiz: ").strip())
                t = float(input("Tugas: ").strip())
                u = float(input("UTS: ").strip())
                a = float(input("UAS: ").strip())
                rekap.set_penilaian(nim, q, t, u, a)
                print("✅ Nilai diperbarui.")

            elif pilih == "5":
                tampilkan_rekap(rekap.rekap())

            elif pilih == "6":
                content = build_markdown_report(rekap.rekap())
                save_text(out_dir / "report.md", content)
                print("✅ Laporan berhasil disimpan di out/report.md")

            elif pilih == "7":
                print("👋 Terima kasih, program selesai.")
                break

            else:
                print("⚠️ Pilihan tidak dikenal. Coba lagi.")

        except Exception as e:
            print("❌ Terjadi error:", e)


# =====================================================
# Entry point aplikasi
# =====================================================
if __name__ == "__main__":
    menu()
