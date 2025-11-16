import tkinter as tk
from tkinter import ttk

def tampilkan_frame_1():
    frame_1.tkraise()

def tampilkan_frame_2():
    frame_2.tkraise()

def tampilkan_frame_3():
    frame_3.tkraise()
    tampilkan_data()

def tampilkan_frame_4():
    frame_4.tkraise()

def tampilkan_frame_5():
    frame_5.tkraise()

def tampilkan_frame_6():
    frame_6.tkraise()

def masuk():
    username = "belibus"
    password = "psnTiKeT67"

    username_input = entry_username.get()
    password_input = entry_password.get()

    if username_input == username and password_input == password:
        label_masuk.config(text = "Login berhasil!", foreground="#63A361", font=("Noto Sans", 12, "bold"))
        button_lanjut.pack(pady=5)
    elif username_input == username and password_input and password_input != password:
        label_masuk.config(text = "Password masih salah.", foreground="#DC0E0E", font=("Noto Sans", 12, "bold"))
    else:
        label_masuk.config(text = "Terdapat kesalahan pada username atau password.", foreground="#DC0E0E", 
                           font=("Noto Sans", 12, "bold"))

data_pemesanan = []

def pesan():
    nama_input = entry_nama.get()
    kelas_input = kelas_pilih.get()
    rute_input = rute_pilih.get()
    jumlah_input = entry_jumlah.get()
    harga_input = entry_harga.get()

    if nama_input and kelas_input and rute_input and jumlah_input and harga_input:
        data_pemesanan.append({"Nama": nama_input, "Kelas": kelas_input, "Rute": rute_input,
                               "Jumlah": jumlah_input, "Harga": harga_input})
        entry_nama.delete(0, tk.END)
        kelas_pilih.set("Ekonomi")
        rute_pilih.set("Surabaya-Semarang")
        entry_jumlah.delete(0, tk.END)
        entry_harga.delete(0, tk.END)
        
        label_pesan.config(text = "Tiket berhasil dipesan!", foreground="#63A361", font=("Noto Sans", 12, "bold"))
        label_pesan.pack(pady=5)

    elif nama_input == "" or jumlah_input == "" or harga_input == "":
        label_pesan.config(text = "Semua data harus diisi!", foreground="#DC0E0E", font=("Noto Sans", 12, "bold"))
        label_pesan.pack(pady=5)

def tampilkan_data():
    for i in tabel_lihat.get_children():
        tabel_lihat.delete(i)
    if data_pemesanan:
        for d in data_pemesanan:
            tabel_lihat.insert("", tk.END, values=(d["Nama"], d["Kelas"], d["Rute"],
                                                   d["Jumlah"], d["Harga"]))
    else:
        tabel_lihat.insert("", tk.END, values=("Belum ada data", "-", "-", "-", "-"))

def cari_data():
    kolom_dicari = cari_pilih.get()
    cari_input = entry_cari.get().lower()

    for i in tabel_cari.get_children():
        tabel_cari.delete(i)
    
    hasil_cari = []

    if not cari_input:
        tabel_cari.insert("", tk.END, values = ("Pencarian masih kosong", "-", "-", "-", "-"))
    else:
        if kolom_dicari == "Nama Lengkap":
            for d in data_pemesanan:
                if cari_input in d["Nama"].lower():
                    hasil_cari.append(d)

            if hasil_cari:
                for d in hasil_cari:
                    tabel_cari.insert("", tk.END, values=(d["Nama"], d["Kelas"], d["Rute"], 
                                                        d["Jumlah"], d["Harga"]))
            else:
                tabel_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-", "-", "-"))
        elif kolom_dicari == "Kelas Bus":
            for d in data_pemesanan:
                if cari_input in d["Kelas"].lower():
                    hasil_cari.append(d)

            if hasil_cari:
                for d in hasil_cari:
                    tabel_cari.insert("", tk.END, values=(d["Nama"], d["Kelas"], d["Rute"], 
                                                        d["Jumlah"], d["Harga"]))
            else:
                tabel_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-", "-", "-"))
        elif kolom_dicari == "Rute Perjalanan":
            for d in data_pemesanan:
                if cari_input in d["Rute"].lower():
                    hasil_cari.append(d)

            if hasil_cari:
                for d in hasil_cari:
                    tabel_cari.insert("", tk.END, values=(d["Nama"], d["Kelas"], d["Rute"], 
                                                        d["Jumlah"], d["Harga"]))
            else:
                tabel_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-", "-", "-"))

def hitung_harga():
    jumlah_tiket_input = entry_jumlah_tiket.get()
    harga_tiket_input = entry_harga_tiket.get()

    if jumlah_tiket_input and harga_tiket_input:
        jumlah_tiket = int(jumlah_tiket_input)
        harga_tiket = float(harga_tiket_input)

        harga_total = jumlah_tiket * harga_tiket
        label_harga_total.config(text = f"Rp{harga_total}")

def lihat_laporan():
    data_dilapor = laporan_pilih.get()

    for i in tabel_laporan.get_children():
        tabel_laporan.delete(i)

    if data_dilapor == "Kelas Bus":
        laporan_kelas = {"Ekonomi": {"tiket": 0, 
                                     "hasil": 0},
                         "Premium": {"tiket": 0, 
                                     "hasil": 0}}

        for d in data_pemesanan:
            kelas = d["Kelas"]
            jumlah = int(d["Jumlah"])
            harga = float(d["Harga"])

            laporan_kelas[kelas]["tiket"] += jumlah
            laporan_kelas[kelas]["hasil"] += harga

        for k in laporan_kelas:
            tabel_laporan.insert("", tk.END, values=(k, laporan_kelas[k]["tiket"], laporan_kelas[k]["hasil"]))

    elif data_dilapor == "Rute Perjalanan":
        laporan_rute = {"Surabaya-Semarang": {"tiket": 0, 
                                              "hasil": 0},
                        "Solo-Jakarta": {"tiket": 0, 
                                         "hasil": 0},
                        "Malang-Bandung": {"tiket": 0, 
                                           "hasil": 0}}

        for d in data_pemesanan:
            rute = d["Rute"]
            jumlah = int(d["Jumlah"])
            harga = float(d["Harga"])

            laporan_rute[rute]["tiket"] += jumlah
            laporan_rute[rute]["hasil"] += harga

        for r in laporan_rute:
            tabel_laporan.insert("", tk.END, values=(r, laporan_rute[r]["tiket"], laporan_rute[r]["hasil"]))

    elif data_dilapor == "Penghasilan":
        total_tiket = 0
        total_hasil = 0

        for d in data_pemesanan:
            total_tiket += int(d["Jumlah"])
            total_hasil += float(d["Harga"])

        tabel_laporan.insert("", tk.END, values=("Penghasilan", total_tiket, total_hasil))

window = tk.Tk()
window.title("Aplikasi Pemesanan Tiket Bus")
window.geometry("800x400")

style = ttk.Style()
style.configure("TFrame", background="#8CE4FF")
style.configure("TLabel", background="#8CE4FF", font=("Noto Sans", 12))
style.configure("TButton", background="#8CE4FF", font=("Noto Sans", 10, "bold"))
style.configure("TEntry", background="#8CE4FF", fieldbackground="#F9F8F6", font=("Noto Sans", 12, "bold"), width=100)
style.configure("TCombobox", background="#8CE4FF", fieldbackground="#F9F8F6", font=("Noto Sans", 12))
style.configure("TRadiobutton", background="#8CE4FF", fieldbackground="#F9F8F6", font=("Noto Sans", 12))
style.configure("Treeview.Heading", font=("Noto Sans", 12, "bold"), background="#AAC4F5", foreground="#000000")
style.configure("Treeview", background="#F9F8F6", fieldbackground="#F9F8F6", foreground="#000000")

frame_1 = ttk.Frame(window)
frame_2 = ttk.Frame(window)
frame_3 = ttk.Frame(window)
frame_4 = ttk.Frame(window)
frame_5 = ttk.Frame(window)
frame_6 = ttk.Frame(window)

ttk.Label(frame_1, text = "LOGIN", font=("Noto Sans", 16, "bold")).pack(pady=5)

ttk.Label(frame_1, text = "Username: ").pack(pady=5)

entry_username = ttk.Entry(frame_1)
entry_username.pack()

ttk.Label(frame_1, text = "Password: ").pack(pady=5)

entry_password = ttk.Entry(frame_1)
entry_password.pack()

ttk.Button(frame_1, text = "Masuk", command = masuk, takefocus=False).pack(pady=5)

label_masuk = ttk.Label(frame_1)
label_masuk.pack(pady=5)

button_lanjut = ttk.Button(frame_1, text = "Berikutnya", command = tampilkan_frame_2, takefocus=False)

ttk.Label(frame_2, text = "PEMESANAN TIKET BUS", font=("Noto Sans", 16, "bold")).pack(pady=5)

frame_pemesanan = ttk.Frame(frame_2)
frame_pemesanan.pack()

ttk.Label(frame_pemesanan, text = "Nama Lengkap: ").grid(row=0, column=0, pady=5)
ttk.Label(frame_pemesanan, text = "Kelas Bus: ").grid(row=1, column=0, pady=5)
ttk.Label(frame_pemesanan, text = "Rute Perjalanan: ").grid(row=2, column=0, pady=5)
ttk.Label(frame_pemesanan, text = "Jumlah Tiket: ").grid(row=3, column=0, pady=5)
ttk.Label(frame_pemesanan, text = "Harga Total: ").grid(row=4, column=0, pady=5)

entry_nama = ttk.Entry(frame_pemesanan)
entry_nama.grid(row=0, column=1)

kelas_bus = ["Ekonomi", "Premium"]
kelas_pilih = tk.StringVar(value="Ekonomi")
for i in range(len(kelas_bus)):
    ttk.Radiobutton(frame_pemesanan, text = kelas_bus[i], variable=kelas_pilih, 
                    value=kelas_bus[i], takefocus=False).grid(row=1, column=i+1, pady=3)

rute_perjalanan = ["Surabaya-Semarang", "Solo-Jakarta","Malang-Bandung"]
rute_pilih = tk.StringVar(value="Surabaya-Semarang")
combo_rute = ttk.Combobox(frame_pemesanan, textvariable=rute_pilih, values=rute_perjalanan, state="readonly")
combo_rute.grid(row=2, column=1, pady=3)

entry_jumlah = ttk.Entry(frame_pemesanan)
entry_jumlah.grid(row=3, column=1, pady=3)

entry_harga = ttk.Entry(frame_pemesanan)
entry_harga.grid(row=4, column=1, pady=3)

ttk.Button(frame_2, text = "Pesan Tiket", command = pesan, takefocus=False).pack(pady=5)

frame_button_2 = ttk.Frame(frame_2)
frame_button_2.pack()

ttk.Button(frame_button_2, text = "Lihat Data Pesanan", command = tampilkan_frame_3, takefocus=False).grid(row=0, column=0, pady=3)
ttk.Button(frame_button_2, text = "Cari Data Pesanan", command = tampilkan_frame_4, takefocus=False).grid(row=0, column=1, pady=3)
ttk.Button(frame_button_2, text = "Cek Harga Tiket", command = tampilkan_frame_5, takefocus=False).grid(row=0, column=2, pady=3)
ttk.Button(frame_button_2, text = "Laporan Penjualan", command = tampilkan_frame_6, takefocus=False).grid(row=0, column=3, pady=3)

frame_hitung = ttk.Frame(frame_2)
frame_hitung.pack(pady=10)

ttk.Label(frame_hitung, text = "Jumlah Tiket: ").grid(row=0, column=0)
ttk.Label(frame_hitung, text = "Harga Tiket: ").grid(row=0, column=1)
ttk.Label(frame_hitung, text = "Harga Total: ").grid(row=0, column=2)

entry_jumlah_tiket = ttk.Entry(frame_hitung, width=15)
entry_jumlah_tiket.grid(row=1, column=0)

entry_harga_tiket = ttk.Entry(frame_hitung, width=15)
entry_harga_tiket.grid(row=1, column=1)

label_harga_total = ttk.Label(frame_hitung, text = "Rp0")
label_harga_total.grid(row=1, column=2)

ttk.Button(frame_hitung, text = "Hitung", command = hitung_harga, takefocus=False).grid(row=2, column=1)

label_pesan = ttk.Label(frame_2)

ttk.Label(frame_3, text = "TABEL PEMESANAN TIKET", font=("Noto Sans", 16, "bold")).pack(pady=5)

kolom_1 = ["Nama Lengkap", "Kelas Bus", "Rute Perjalanan", "Jumlah Tiket", "Harga Tiket"]
tabel_lihat = ttk.Treeview(frame_3, columns = kolom_1, show="headings", height="10")
for kolom in kolom_1:
    tabel_lihat.heading(kolom, text = kolom)
tabel_lihat.pack(pady=5)

ttk.Button(frame_3, text = "Kembali", command = tampilkan_frame_2, takefocus=False).pack(pady=5)

ttk.Label(frame_4, text = "CARI PEMESANAN", font=("Noto Sans", 16, "bold")).pack(pady=5)

frame_pencarian = ttk.Frame(frame_4)
frame_pencarian.pack()

ttk.Label(frame_4, text = "Cari Berdasarkan: ").pack(pady=5)

cari = ["Nama Lengkap", "Kelas Bus", "Rute Perjalanan"]
cari_pilih = tk.StringVar(value="Nama Lengkap")
for j in range(len(cari)):
    ttk.Radiobutton(frame_pencarian, text = cari[j], variable = cari_pilih, 
                    value = cari[j], takefocus=False).grid(row=0, column=j)

entry_cari = ttk.Entry(frame_pencarian)
entry_cari.grid(row=1, column=1)

ttk.Button(frame_pencarian, text = "Cari", command = cari_data, takefocus=False).grid(row=2, column=1)

kolom_2 = ["Nama Lengkap", "Kelas Bus", "Rute Perjalanan", "Jumlah Tiket", "Harga Tiket"]
tabel_cari = ttk.Treeview(frame_4, columns = kolom_2, show="headings", height="15")
for kolom in kolom_2:
    tabel_cari.heading(kolom, text = kolom)
tabel_cari.pack(pady=5)

ttk.Button(frame_4, text = "Kembali", command = tampilkan_frame_2, takefocus=False).pack(pady=5)

ttk.Label(frame_5, text = "HARGA TIKET BUS", font=("Noto Sans", 16, "bold")).pack(pady=5)

data_rute = ["Surabaya-Semarang", "Solo-Jakarta", "Malang-Bandung"]
data_kelas = ["Ekonomi", "Premium"]
data_harga = ["Rp150000", "Rp200000", "Rp250000", "Rp300000", "Rp350000", "Rp400000"]

kolom_3 = ["Rute Perjalanan", "Kelas Bus", "Harga Tiket"]
tabel_harga = ttk.Treeview(frame_5, columns = kolom_3, show="headings", height=10)
for kolom in kolom_3:
    tabel_harga.heading(kolom, text = kolom)
tabel_harga.pack(pady=5)

index = 0
for rute in data_rute:
    for kelas in data_kelas:
        harga = data_harga[index]
        tabel_harga.insert("", tk.END, values=(rute, kelas, harga))
        index += 1

ttk.Button(frame_5, text = "Kembali", command = tampilkan_frame_2, takefocus=False).pack(pady=5)

ttk.Label(frame_6, text = "LAPORAN PENJUALAN TIKET BUS", font=("Noto Sans", 16, "bold")).pack(pady=5)

frame_laporan = ttk.Frame(frame_6)
frame_laporan.pack()

ttk.Button(frame_6, text = "Pilih", command = lihat_laporan, takefocus=False).pack(pady=5)

laporan = ["Kelas Bus", "Rute Perjalanan", "Penghasilan"]
laporan_pilih = tk.StringVar(value="Kelas Bus")
for k in range(len(laporan)):
    ttk.Radiobutton(frame_laporan, text = laporan[k], variable = laporan_pilih,
                    value = laporan[k], takefocus=False).grid(row=0, column=k)

kolom_4 = ["Kategori", "Jumlah Tiket", "Pendapatan"]
tabel_laporan = ttk.Treeview(frame_6, columns = kolom_4, show="headings", height=10)
for kolom in kolom_4:
    tabel_laporan.heading(kolom, text = kolom)
tabel_laporan.pack(pady=5)

ttk.Button(frame_6, text = "Kembali", command = tampilkan_frame_2, takefocus=False).pack(pady=5)

frames = [frame_1, frame_2, frame_3, frame_4, frame_5, frame_6]
for frame in frames:
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)
frame_1.tkraise()

window.mainloop()
