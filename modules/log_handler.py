from modules.db_handler import DatabaseHandler

JENIS_VALID = ("add", "find", "update", "delete")


class LogHandler:
    def __init__(self, db=None):
        self.db = db or DatabaseHandler()

    def add_log(self, jenis_transaksi):
        if jenis_transaksi not in JENIS_VALID:
            print(f"Jenis transaksi tidak valid: {jenis_transaksi}")
            return False

        query = "INSERT INTO log_aktivitas (jenis_transaksi) VALUES (%s)"
        hasil = self.db.execute_query(query, (jenis_transaksi,))
        return bool(hasil)

    def get_logs(self):
        query = """
            SELECT id_log, jenis_transaksi, waktu_transaksi
            FROM log_aktivitas
            ORDER BY id_log DESC
        """
        return self.db.fetch_all(query) or []

    def catat_log(self, jenis_transaksi):
        return self.add_log(jenis_transaksi)

    def tampilkan_log(self):
        logs = self.get_logs()
        if not logs:
            print("Belum ada riwayat aktivitas.")
            return []

        print("\n=== RIWAYAT LOG AKTIVITAS ===")
        for row in logs:
            print(f"[{row['id_log']}] {row['waktu_transaksi']} - {row['jenis_transaksi'].upper()}")
        return logs

if __name__ == "__main__":
    log = LogHandler()

    if log.add_log("add"):
        print("Log berhasil dicatat!")

    print("Daftar log terbaru:")
    for baris in log.get_logs():
        print(baris)

    log.db.close()