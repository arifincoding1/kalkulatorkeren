import tkinter as tk

print("kalkulator versi arifin ")

class Kalkulatorkeren:
    def __init__(self, master):
        self.master = master
        self.master.title("Kalkulator Keren")
        self.master.geometry("400x550")  # window lebih besar
        self.master.resizable(False, False)
        self.expression = ""

        # Entry untuk menampilkan ekspresi dan hasil
        self.entry = tk.Entry(master, font=("Helvetica", 28), bd=5, relief="ridge", justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=15, sticky="nsew")

        # Tombol-tombol kalkulator
        tombol = [
            ('7', "#f0f0f0"), ('8', "#f0f0f0"), ('9', "#f0f0f0"), ('/', "#ff9999"),
            ('4', "#f0f0f0"), ('5', "#f0f0f0"), ('6', "#f0f0f0"), ('*', "#ff9999"),
            ('1', "#f0f0f0"), ('2', "#f0f0f0"), ('3', "#f0f0f0"), ('-', "#ff9999"),
            ('C', "#ffcc99"), ('0', "#f0f0f0"), ('=', "#99ff99"), ('+', "#ff9999")
        ]

        # Membuat tombol secara grid 4x4 dengan expand penuh
        row_val = 1
        col_val = 0

        for (text, warna) in tombol:
            action = lambda x=text: self.klik_tombol(x)
            btn = tk.Button(master,
                      text=text,
                      bg=warna,
                      fg="black",
                      font=("Helvetica", 22),
                      bd=2,
                      relief="raised",
                      command=action)
            btn.grid(row=row_val, column=col_val, padx=5, pady=5, sticky="nsew")
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

        # Buat semua kolom dan baris expand proporsional
        for i in range(4):
            master.columnconfigure(i, weight=1)
        for i in range(5):
            master.rowconfigure(i, weight=1)

    # Fungsi tombol
    def klik_tombol(self, tombol):
        if tombol == "C":
            self.expression = ""
            self.update_entry()
        elif tombol == "=":
            try:
                hasilnya = str(eval(self.expression))
                self.expression = hasilnya
                self.update_entry()
            except:
                self.expression = ""
                self.update_entry()
                self.entry.insert(tk.END, "Error")
        else:
            self.expression += tombol
            self.update_entry()

    # Update entry
    def update_entry(self):
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.expression)


# Jalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = Kalkulatorkeren(root)
    root.mainloop()
