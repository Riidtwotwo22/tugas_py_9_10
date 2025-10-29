class Penilaian:
    """Kelas untuk menyimpan nilai mahasiswa."""

    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def _validasi(self, nilai):
        """Validasi bahwa nilai berada dalam rentang 0–100."""
        if not (0 <= nilai <= 100):
            raise ValueError("Nilai harus antara 0–100")

    def nilai_akhir(self):
        """Hitung nilai akhir berdasarkan bobot: 15%, 25%, 25%, 35%."""
        for n in [self.quiz, self.tugas, self.uts, self.uas]:
            self._validasi(n)
        return (
            0.15 * self.quiz +
            0.25 * self.tugas +
            0.25 * self.uts +
            0.35 * self.uas
        )
