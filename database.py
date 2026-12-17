import sqlite3


class UserDatabase:

    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.c = self.conn.cursor()
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                name TEXT,
                phone_number TEXT,
                email TEXT
            )
        """)
        self.conn.commit()

    def insert_user(self, user_id, name, phone_number, email):
        try:
            self.c.execute(
                "INSERT INTO users (id, name, phone_number, email) VALUES (?, ?, ?, ?)",
                (user_id, name, phone_number, email),
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            self.conn.rollback()
            return False

    def get_user(self, user_id):
        self.c.execute(
            "SELECT id, name, phone_number, email FROM users WHERE id = ?",
            (user_id,),
        )
        return self.c.fetchone()

    def get_all_users(self):
        self.c.execute("SELECT id, name, phone_number, email FROM users ORDER BY CAST(id AS INTEGER)")
        return self.c.fetchall()

    def update_user(self, user_id, name, phone_number, email):
        self.c.execute(
            "UPDATE users SET name = ?, phone_number = ?, email = ? WHERE id = ?",
            (name, phone_number, email, user_id),
        )
        self.conn.commit()
        return self.c.rowcount > 0

    def delete_user(self, user_id):
        self.c.execute("DELETE FROM users WHERE id = ?", (user_id,))
        self.conn.commit()
        return self.c.rowcount > 0

    def close(self):
        self.conn.close()
