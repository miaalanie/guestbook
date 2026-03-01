import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import cv2
import os
from datetime import datetime
from MysqlConfig import MysqlConfig  # Pastikan MysqlConfig terhubung dengan konfigurasi database Anda

class LoginTamu:
    def __init__(self, master):
        self.master = master
        self.master.title("Kehadiran Tamu")
        self.master.configure(bg="dark orange")

        self.atur_layar()
        self.bagian_kiri()
        self.kotak_absen()

    def atur_layar(self):
        lebarscreen = self.master.winfo_screenwidth()
        tinggiscreen = self.master.winfo_screenheight()

        lebarlayar = 1000
        tinggilayar = 600

        x = (lebarscreen - lebarlayar) // 2
        y = (tinggiscreen - tinggilayar) // 2

        self.master.geometry(f"{lebarlayar}x{tinggilayar}+{x}+{y}")

    def bagian_kiri(self):
        frame_kiri = tk.Frame(self.master, bg="dark orange")
        frame_kiri.place(relx=0, rely=0.05, relwidth=0.2, relheight=0.4)

        logo1 = Image.open("image/polikami-logo.png")
        width, height = logo1.size
        new_width = 100
        new_height = int(height * (new_width / width))
        logo1 = logo1.resize((new_width, new_height))

        logopoltek = ImageTk.PhotoImage(logo1)

        icon1 = tk.Label(frame_kiri, image=logopoltek, bg="dark orange")
        icon1.image = logopoltek  # Keep a reference to the image to prevent garbage collection
        icon1.pack(ipady=20)

        labelKiri = tk.Label(frame_kiri, text="Politeknik Sukabumi", font=("Georgia", 12, "bold"), fg="white", bg="dark orange")
        labelKiri.pack()

        labelKiri2 = tk.Label(frame_kiri, text="Selamat Datang", font=("Comic San MS", 18), fg="white", bg="dark orange")
        labelKiri2.pack(pady=20)

    def kotak_absen(self):
        frame_kotak = tk.Frame(self.master, padx=20, pady=20)
        frame_kotak.place(relx=0.24, rely=0.1, relwidth=0.74, relheight=0.8)

        labeljudul = tk.Label(frame_kotak, text="Daftar Hadir Tamu", font=("Georgia", 18, "bold"), fg="OrangeRed3")
        labeljudul.place(relx=0.1, rely=0.05)

        self.form_tamu(frame_kotak)

        btnselesai = tk.Button(frame_kotak, text="Selesai", font=("Georgia", 12, "bold"), bg="dark orange",
                                    fg="white", command=self.simpan_data_tamu)
        btnselesai.place(relx=0.1, rely=0.85)

        self.ambil_foto(frame_kotak)

    def form_tamu(self, parent):
        frame_form = tk.Frame(parent)
        frame_form.place(relx=0.1, rely=0.2, relwidth=0.35, relheight=0.6)

        labeljudul = tk.Label(frame_form, text="Isi Data", font=("Georgia", 12, "bold"))
        labeljudul.grid(column=0, row=0, pady=10, sticky="sw")

        labelnama = tk.Label(frame_form, text="Nama", font=("Georgia", 12))
        labelnama.grid(column=0, row=1, pady=10, sticky="w")
        self.entrynama = tk.Entry(frame_form, font=("Georgia", 12))
        self.entrynama.grid(column=1, row=1, pady=10, padx=5)

        labelasal = tk.Label(frame_form, text="Asal Instansi", font=("Georgia", 12))
        labelasal.grid(column=0, row=2, pady=10, sticky="w")
        self.entryasal = tk.Entry(frame_form, font=("Georgia", 12))
        self.entryasal.grid(column=1, row=2, pady=10, padx=5)

        labeltelp = tk.Label(frame_form, text="No. Telepon", font=("Georgia", 12))
        labeltelp.grid(column=0, row=3, pady=10, sticky="w")
        self.entrytelp = tk.Entry(frame_form, font=("Georgia", 12), validate="key")
        self.entrytelp.config(validatecommand=(frame_form.register(self.hanya_angka), "%P"))
        self.entrytelp.grid(column=1, row=3, pady=10, padx=5)

        labelgender = tk.Label(frame_form, text="Gender", font=("Georgia", 12))
        labelgender.grid(column=0, row=4, pady=10, sticky="w")
        self.gender_pilihan = tk.StringVar(value="Laki-laki")
        self.gender1 = tk.Radiobutton(frame_form, text="Laki-laki", variable=self.gender_pilihan, value="Laki-laki", font=("Georgis 11"))
        self.gender2 = tk.Radiobutton(frame_form, text="Perempuan", variable=self.gender_pilihan, value="Perempuan", font=("Georgis 11"))
        self.gender1.grid(column=1, row=4, pady=10, padx=5, sticky=tk.W)
        self.gender2.grid(column=1, row=4, pady=10, padx=5, sticky=tk.E)

        labelwaktu = tk.Label(frame_form, text="Waktu", font=("Georgia", 12))
        labelwaktu.grid(column=0, row=5, pady=10, sticky="w")
        self.entrywaktu = tk.Entry(frame_form, font=("Georgia", 12))
        self.entrywaktu.grid(column=1, row=5, pady=10, padx=5)
        self.update_time()

    def update_time(self):
        now = datetime.now().strftime("%H:%M:%S")
        self.entrywaktu.configure(state="normal")
        self.entrywaktu.delete(0, tk.END)
        self.entrywaktu.insert(0, now)
        self.entrywaktu.configure(state="readonly")
        self.master.after(1000, self.update_time)

    def hanya_angka(self, string_input):
        if string_input.isdigit() or string_input == "":
            return True
        else:
            return False

    def ambil_foto(self, parent):
        frame_foto = tk.Frame(parent)
        frame_foto.place(relx=0.52, rely=0.19, relwidth=0.4, relheight=0.6)

        label_foto = tk.Label(frame_foto, text="Ambil Foto", font=("Georgia", 12, "bold"))
        label_foto.pack(pady=10, anchor="w")

        self.video_label = tk.Label(frame_foto)
        self.video_label.pack(fill="both")

        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            messagebox.showerror("Error", "Camera not found or is in use.")
        else:
            self.update_frame()

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image=img)
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
        self.video_label.after(10, self.update_frame)

    def simpan_data_tamu(self):
        nama = self.entrynama.get().strip()
        asal_instansi = self.entryasal.get().strip()
        no_telp = self.entrytelp.get().strip()
        gender = self.gender_pilihan.get()
        waktu = self.entrywaktu.get().strip()

        # Validate input
        if not nama or not asal_instansi or not no_telp or not gender or not waktu:
            messagebox.showinfo(title="Info", message="Semua kolom harus diisi!")
            return

        # Simpan data tamu ke database
        self.simpan_ke_database(nama, asal_instansi, no_telp, gender, waktu)

    def simpan_ke_database(self, nama, asal_instansi, no_telp, gender, waktu):
        try:
            self.koneksi = MysqlConfig(self.master)  # Sesuaikan dengan objek koneksi database Anda
            query = """INSERT INTO tamu (nama, asal_instansi, no_telp, gender, waktu) VALUES (%s, %s, %s, %s, %s)"""
            data = (nama, asal_instansi, no_telp, gender, waktu)
            self.koneksi.execute_query(query, data)
            self.koneksi.commit()
            messagebox.showinfo("Info", "Data tamu berhasil disimpan!")
            self.koneksi.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    def __del__(self):
        if hasattr(self, 'cap'):
            self.cap.release()

def main():
    root = tk.Tk()
    app = LoginTamu(root)
    root.mainloop()

if __name__ == "__main__":
    main()
