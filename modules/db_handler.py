import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


class DatabaseHandler:
    def __init__(self, config=None):
        self.config = config or DB_CONFIG
        self.connection = None

    def connect(self):
        if self.connection and self.connection.is_connected():
            return self.connection
        try:
            self.connection = mysql.connector.connect(**self.config)
            return self.connection
        except Error as e:
            print(f"Gagal konek ke MySQL: {e}")
            self.connection = None
            return None

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            self.connection = None

    def get_koneksi(self):
        return self.connect()

    def tutup_koneksi(self):
        self.close()    

    def execute_query(self, query, params=None):
        conn = self.connect()
        if not conn:
            return None
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                conn.commit()
                return cursor.rowcount
        except Error as e:
            if conn.is_connected():
                conn.rollback()
            print(f"Error query: {e}")
            return None

    def fetch_all(self, query, params=None):
        conn = self.connect()
        if not conn:
            return None
        try:
            conn.commit()  # Akhiri snapshot lama agar selalu membaca data terbaru dari client lain
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchall()
        except Error as e:
            print(f"Error ambil data: {e}")
            return None

    def fetch_one(self, query, params=None):
        conn = self.connect()
        if not conn:
            return None
        try:
            conn.commit()  # Akhiri snapshot lama agar selalu membaca data terbaru dari client lain
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchone()
        except Error as e:
            print(f"Error ambil data: {e}")
            return None


if __name__ == "__main__":
    db = DatabaseHandler()
    conn = db.connect()
    if conn:
        print("Koneksi berhasil:", conn.database)
        db.close()