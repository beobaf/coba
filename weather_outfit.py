import tkinter as tk
from tkinter import messagebox
import requests
import random

# ===================== API KEY =====================
API_KEY = "3c8ed265007055669754c80e0a39006d"

# ===================== QUOTE Y2K =====================
quotes_y2k = [
    "💿 Loading your outfit... please wait",
    "🛸 Welcome to Y2K Weather System",
    "📟 Weather scan complete!",
    "✨ Stay iconic like it's 2000",
    "🖥️ System ready. Have a nice day!"
]

# ===================== FUNGSI =====================
def cek_cuaca():
    kota = entry_kota.get()

    if kota == "":
        messagebox.showwarning("Peringatan", "Nama kota tidak boleh kosong")
        return

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={kota}&units=metric&appid={API_KEY}"
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            messagebox.showerror("Error", "Data cuaca tidak ditemukan")
            return

        suhu = data["main"]["temp"]
        cuaca = data["weather"][0]["description"].title()

        # ===== ALGORITMA PERCABANGAN =====
        if suhu > 30:
            pakaian = "Baju Tipis"
            tambahan = "Topi & Payung"
            emoji = "☀️"
            mood = "🔥 Hot Girl Era"
        elif suhu >= 25:
            pakaian = "Baju Santai"
            tambahan = "Topi"
            emoji = "🌤️"
            mood = "🎧 Chill Pop Star"
        elif suhu >= 20:
            pakaian = "Baju Lengan Panjang"
            tambahan = "Jaket & Payung"
            emoji = "🌥️"
            mood = "💿 Soft Cyber Mood"
        else:
            pakaian = "Baju Tebal"
            tambahan = "Jaket, Payung, Jas Hujan"
            emoji = "❄️"
            mood = "🛸 Cozy Hacker Vibes"

        quote = random.choice(quotes_y2k)

        hasil.set(
            f"{emoji} Y2K WEATHER SYSTEM {emoji}\n\n"
            f"Kota   : {kota}\n"
            f"Suhu   : {suhu} °C\n"
            f"Cuaca  : {cuaca}\n"
            f"Mood   : {mood}\n\n"
            f"REKOMENDASI OUTFIT:\n"
            f"• {pakaian}\n"
            f"• Tambahan: {tambahan}\n\n"
            f"{quote}"
        )

    except:
        messagebox.showerror("Error", "Terjadi kesalahan saat mengambil data")

# ===================== GUI =====================
root = tk.Tk()
root.title("Y2K Weather Outfit Assistant")
root.geometry("440x480")
root.resizable(False, False)
root.configure(bg="#f472b6")  # pink Y2K

# Font
title_font = ("Comic Sans MS", 16, "bold")
label_font = ("Segoe UI", 11)
button_font = ("Segoe UI", 11, "bold")
result_font = ("Segoe UI", 11)

# Frame utama
frame = tk.Frame(root, bg="#a855f7", bd=3, relief="ridge")
frame.pack(padx=15, pady=15, fill="both", expand=True)

# Judul
tk.Label(
    frame,
    text="🌈 Y2K Weather & Outfit 🌈",
    font=title_font,
    bg="#a855f7",
    fg="white"
).pack(pady=10)

# Input kota
tk.Label(
    frame,
    text="Masukkan Nama Kota",
    font=label_font,
    bg="#a855f7",
    fg="white"
).pack()

entry_kota = tk.Entry(
    frame,
    width=30,
    font=label_font,
    relief="solid",
    bd=2
)
entry_kota.pack(pady=8)

# Tombol
tk.Button(
    frame,
    text="🚀 CEK CUACA",
    font=button_font,
    command=cek_cuaca,
    bg="#22c55e",
    fg="white",
    activebackground="#16a34a",
    relief="raised",
    padx=10,
    pady=5
).pack(pady=10)

# Output
hasil = tk.StringVar()
output_label = tk.Label(
    frame,
    textvariable=hasil,
    font=result_font,
    justify="left",
    wraplength=360,
    bg="#eef2ff",
    fg="#1e293b",
    anchor="nw",
    padx=10,
    pady=10
)
output_label.pack(fill="both", expand=True, padx=5, pady=10)

root.mainloop()
