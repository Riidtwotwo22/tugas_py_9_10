from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class RekapKelas:
    """Kelas untuk mengelola data mahasiswa dan nilai-nilainya."""

    def __init__(self):
        # Menyimpan data mahasiswa dalam bentuk dictionary
        self.data = {}

    def tambah_mahasiswa(self, nim, nama):
        """Menambahkan mahasiswa baru ke dalam rekap kelas."""
        self.data[nim] = {
            "mhs": Mahasiswa(nim, nama),
            "nilai": Penilaian()
        }

    def set_hadir(self, nim, persen):
        """Mengatur persentase kehadiran mahasiswa."""
        if nim in self.data:
            self.data[nim]["mhs"].hadir_persen = persen
        else:
            raise KeyError(f"Mahasiswa dengan NIM {nim} tidak ditemukan")

    def set_penilaian(self, nim, quiz, tugas, uts, uas):
        """Mengatur nilai quiz, tugas, UTS, dan UAS mahasiswa."""
        if nim in self.data:
            self.data[nim]["nilai"] = Penilaian(quiz, tugas, uts, uas)
        else:
            raise KeyError(f"Mahasiswa dengan NIM {nim} tidak ditemukan")

    def predikat(self, nilai):
        """Mengembalikan huruf predikat dari nilai numerik."""
        if nilai >= 85:
            return "A"
        elif nilai >= 75:
            return "B"
        elif nilai >= 65:
            return "C"
        elif nilai >= 55:
            return "D"
        else:
            return "E"

    def rekap(self):
        """Menghasilkan list of dict berisi rekap semua mahasiswa."""
        hasil = []
        for nim, d in self.data.items():
            mhs = d["mhs"]
            nilai = d["nilai"]
            akhir = nilai.nilai_akhir()
            hasil.append({
                "nim": mhs.nim,
                "nama": mhs.nama,
                "hadir": mhs.hadir_persen,
                "akhir": round(akhir, 2),
                "predikat": self.predikat(akhir)
            })
        return hasil
