import tkinter as tk
from tkinter import messagebox
import sqlite3
import math


class App_VSzK:
    def __init__(self, root):
        self.root = root
        self.root.title("Pitagorasz számoló")
        self.conn = sqlite3.connect("pitagorasz.db")
        self.init_db()
        self.create_widgets()

    def init_db(self):
        cur = self.conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS pitagorasz_szamitasok (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                a REAL,
                b REAL,
                c REAL,
                calculated_side TEXT
            )
            """
        )
        self.conn.commit()

    def save_to_db(self, a, b, c, calculated_side):
        cur = self.conn.cursor()
        cur.execute(
            """
            INSERT INTO pitagorasz_szamitasok (a, b, c, calculated_side)
            VALUES (?, ?, ?, ?)
            """,
            (a, b, c, calculated_side)
        )
        self.conn.commit()

    def create_widgets(self):
        label_info = tk.Label(self.root, text="Kérem töltsön ki 2 mezőt a számításhoz!")
        label_info.grid(row=0, column=0, columnspan=2, pady=10)

        label_a = tk.Label(self.root, text="a befogó:")
        label_a.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_a = tk.Entry(self.root)
        self.entry_a.grid(row=1, column=1, padx=5, pady=5)

        label_b = tk.Label(self.root, text="b befogó:")
        label_b.grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_b = tk.Entry(self.root)
        self.entry_b.grid(row=2, column=1, padx=5, pady=5)

        label_c = tk.Label(self.root, text="c átfogó:")
        label_c.grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.entry_c = tk.Entry(self.root)
        self.entry_c.grid(row=3, column=1, padx=5, pady=5)

        btn_szamitas = tk.Button(self.root, text="Számítás", command=self.pitagorasz_VSzK)
        btn_szamitas.grid(row=4, column=0, padx=5, pady=10, sticky="ew")

        btn_torles = tk.Button(self.root, text="Törlés", command=self.clear_fields)
        btn_torles.grid(row=4, column=1, padx=5, pady=10, sticky="ew")

        btn_lekeres = tk.Button(self.root, text="Lekérés", command=self.show_records)
        btn_lekeres.grid(row=5, column=0, padx=5, pady=5, sticky="ew")

        btn_kilepes = tk.Button(self.root, text="Kilépés", command=self.exit_app)
        btn_kilepes.grid(row=5, column=1, padx=5, pady=5, sticky="ew")

        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)

    def pitagorasz_VSzK(self):
        a_str = self.entry_a.get().strip()
        b_str = self.entry_b.get().strip()
        c_str = self.entry_c.get().strip()

        filled = [bool(a_str), bool(b_str), bool(c_str)]
        if sum(filled) != 2:
            messagebox.showerror("Hiba", "Pontosan 2 mezőt kell kitölteni a számításhoz!")
            return

        a = b = c = None

        if a_str:
            try:
                a = float(a_str)
                if a <= 0:
                    messagebox.showerror("Hiba", "Az 'a' értéke nem lehet 0 vagy negatív!")
                    return
            except ValueError:
                messagebox.showerror("Hiba", "Az 'a' mezőben nem szám szerepel!")
                return

        if b_str:
            try:
                b = float(b_str)
                if b <= 0:
                    messagebox.showerror("Hiba", "A 'b' értéke nem lehet 0 vagy negatív!")
                    return
            except ValueError:
                messagebox.showerror("Hiba", "A 'b' mezőben nem szám szerepel!")
                return

        if c_str:
            try:
                c = float(c_str)
                if c <= 0:
                    messagebox.showerror("Hiba", "A 'c' értéke nem lehet 0 vagy negatív!")
                    return
            except ValueError:
                messagebox.showerror("Hiba", "A 'c' mezőben nem szám szerepel!")
                return

        if c is None:
            c = math.sqrt(a * a + b * b)
            self.entry_c.delete(0, tk.END)
            self.entry_c.insert(0, f"{c:.4f}")
            calculated_side = "c"

        elif a is None:
            if b >= c:
                messagebox.showerror("Hiba", "A befogó (b) nem lehet nagyobb vagy egyenlő, mint az átfogó (c)!")
                return
            diff = c * c - b * b
            if diff <= 0:
                messagebox.showerror("Hiba", "A számok nem adnak ki valós befogót.")
                return
            a = math.sqrt(diff)
            self.entry_a.delete(0, tk.END)
            self.entry_a.insert(0, f"{a:.4f}")
            calculated_side = "a"

        elif b is None:
            if a >= c:
                messagebox.showerror("Hiba", "A befogó (a) nem lehet nagyobb vagy egyenlő, mint az átfogó (c)!")
                return
            diff = c * c - a * a
            if diff <= 0:
                messagebox.showerror("Hiba", "A számok nem adnak ki valós befogót.")
                return
            b = math.sqrt(diff)
            self.entry_b.delete(0, tk.END)
            self.entry_b.insert(0, f"{b:.4f}")
            calculated_side = "b"

        else:
            messagebox.showerror("Hiba", "Ismeretlen számítási hiba.")
            return

        self.save_to_db(a, b, c, calculated_side)
        messagebox.showinfo("Siker", "Számítás kész, adat elmentve az adatbázisba!")

    def clear_fields(self):
        self.entry_a.delete(0, tk.END)
        self.entry_b.delete(0, tk.END)
        self.entry_c.delete(0, tk.END)

    def show_records(self):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT id, a, b, c, calculated_side FROM pitagorasz_szamitasok ORDER BY id DESC"
        )
        rows = cur.fetchall()

        win = tk.Toplevel(self.root)
        win.title("Mentett számítások")

        text = tk.Text(win, width=80, height=20)
        text.pack(fill="both", expand=True)

        if not rows:
            text.insert(tk.END, "Még nincs mentett számítás.\n")
        else:
            for r in rows:
                rid, a, b, c, side = r
                text.insert(tk.END, f"#{rid}: a={a:.4f}  b={b:.4f}  c={c:.4f}  oldal: {side}\n")

        text.config(state="disabled")

    def exit_app(self):
        if messagebox.askokcancel("Kilépés", "Biztosan ki szeretne lépni?"):
            try:
                self.conn.close()
            except:
                pass
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = App_VSzK(root)
    root.mainloop()
