import tkinter as tk
from PIL import Image, ImageTk
from tkinter.ttk import Combobox
from datetime import datetime
from tkinter import messagebox
from MysqlConfig import MysqlConfig
import cv2
import io
import os

folder_path = "/ALGORITMA/project/project_akhir3/foto_absen"

class LoginTamu():
    def __init__(self):
        self.master = tk.Tk()
        self.master.title("Kehadiran Tamu")
        self.master.configure(bg="dark orange")
        self.unique_filename = ""

        self.atur_layar()
        self.bagian_kiri()
        self.kotak_absen()
        self.master.mainloop()

    def atur_layar(self):
        self.lebarscreen = self.master.winfo_screenwidth()
        self.tinggiscreen = self.master.winfo_screenheight()

        self.lebarlayar = 1000
        self.tinggilayar = 600

        self.x = (self.lebarscreen - self.lebarlayar) // 2
        self.y = (self.tinggiscreen - self.tinggilayar) // 2

        self.master.geometry(f"{self.lebarlayar}x{self.tinggilayar}+{self.x}+{self.y}")

    def bagian_kiri(self):
        self.frame_kiri = tk.Frame(self.master, bg="dark orange")
        self.frame_kiri.place(relx=0, rely=0.05, relwidth=0.2, relheight=0.4)

        logo1 = Image.open("image/polikami-logo.png")
        width, height = logo1.size
        new_width = 100
        new_height = int(height * (new_width / width))
        logo1 = logo1.resize((new_width, new_height))

        self.logopoltek = ImageTk.PhotoImage(logo1)

        icon1 = tk.Button(self.frame_kiri, image=self.logopoltek, bg="dark orange", bd=0)
        icon1.pack(ipady=20)

        labelKiri = tk.Label(self.frame_kiri, text="Politeknik Sukabumi", font=("Georgia", 12, "bold"), fg="white", bg="dark orange")
        labelKiri.pack()

        labelKiri2 = tk.Label(self.frame_kiri, text="Selamat Datang", font=("Comic San MS", 18), fg="white", bg="dark orange")
        labelKiri2.pack(pady=20)

    def kotak_absen(self):
        self.frame_kotak = tk.Frame(self.master, padx=20, pady=20)
        self.frame_kotak.place(relx=0.24, rely=0.1, relwidth=0.74, relheight=0.8)

        labeljudul = tk.Label(self.frame_kotak, text="Daftar Hadir Tamu", font=("Georgia", 18, "bold"), fg="OrangeRed3")
        labeljudul.place(relx=0.1, rely=0.05)

        self.form_tamu()

        self.btnselesai = tk.Button(self.frame_kotak, text="Selesai", font=("Georgia", 12, "bold"), bg="dark orange",
                                    fg="white", command=self.simpan_data)
        self.btnselesai.place(relx=0.1, rely=0.85)

        self.ambil_foto()

        self.btnfoto = tk.Button(self.frame_kotak, text="Capture", font=("Georgia", 12, "bold"), bg="dark orange",
                                fg="white", command=self.capture_photo)
        self.btnfoto.place(relx=0.52, rely=0.85)

    def form_tamu(self):
        self.frame_form = tk.Frame(self.frame_kotak)
        self.frame_form.place(relx=0.1, rely=0.2, relwidth=0.35, relheight=0.6)

        labeljudul = tk.Label(self.frame_form, text="Isi Data", font=("Georgia", 12, "bold"))
        labeljudul.grid(column=0, row=0, pady=10, sticky="sw")

        labelnama = tk.Label(self.frame_form, text="Nama", font=("Georgia", 12))
        labelnama.grid(column=0, row=1, pady=10, sticky="w")
        self.entrynama = tk.Entry(self.frame_form, font=("Georgia", 12))
        self.entrynama.grid(column=1, row=1, pady=10, padx=5)

        labelasal = tk.Label(self.frame_form, text="Asal Instansi", font=("Georgia", 12))
        labelasal.grid(column=0, row=2, pady=10, sticky="w")
        self.entryasal = tk.Entry(self.frame_form, font=("Georgia", 12))
        self.entryasal.grid(column=1, row=2, pady=10, padx=5)

        labeltelp = tk.Label(self.frame_form, text="No. Telepon", font=("Georgia", 12))
        labeltelp.grid(column=0, row=3, pady=10, sticky="w")
        self.entrytelp = tk.Entry(self.frame_form, font=("Georgia", 12), validate="key")
        self.entrytelp.config(validatecommand=(self.frame_form.register(self.hanya_angka), "%P"))
        self.entrytelp.grid(column=1, row=3, pady=10, padx=5)

        labelgender = tk.Label(self.frame_form, text="Gender", font=("Georgia", 12))
        labelgender.grid(column=0, row=4, pady=10, sticky="w")
        self.gender_pilihan = tk.StringVar(value="Laki-laki")
        self.gender1 = tk.Radiobutton(self.frame_form, text="Laki-laki", variable=self.gender_pilihan, value="Laki-laki", font=("Georgis 11"))
        self.gender2 = tk.Radiobutton(self.frame_form, text="Perempuan", variable=self.gender_pilihan, value="Perempuan", font=("Georgis 11"))
        self.gender1.grid(column=1, row=4, pady=10, padx=5, sticky=tk.W)
        self.gender2.grid(column=1, row=4, pady=10, padx=5, sticky=tk.E)

        labelwaktu = tk.Label(self.frame_form, text="Waktu", font=("Georgia", 12))
        labelwaktu.grid(column=0, row=5, pady=10, sticky="w")
        self.entrywaktu = tk.Entry(self.frame_form, font=("Georgia", 12))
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

    def capture_photo(self):
        cap = cv2.VideoCapture(0)  # Use cv2.CAP_DSHOW for Windows if necessary
        if not cap.isOpened():
            messagebox.showerror("Error", "Camera not found or is in use.")
            return None
        
        ret, frame = cap.read()
        cap.release()

        if not ret:
            messagebox.showerror("Error", "Failed to capture image.")
            return None

        # Generate a unique filename for each photo
        self.unique_filename = f"photo_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
        file_path = os.path.join(folder_path, self.unique_filename)
        cv2.imwrite(file_path, frame)

        image = Image.open(file_path)
        return image
        
    def ambil_foto(self):
        self.frame_foto = tk.Frame(self.frame_kotak)
        self.frame_foto.place(relx=0.52, rely=0.19, relwidth=0.4, relheight=0.6)

        label_foto = tk.Label(self.frame_foto, text="Ambil Foto", font=("Georgia", 12, "bold"))
        label_foto.pack(pady=10, anchor="w")

        video_label = tk.Label(self.frame_foto)
        video_label.pack(fill="both")

        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if not cap.isOpened():
            messagebox.showerror("Error", "Camera not found or is in use.")
        else:
            self.update_frame(cap, video_label)

    def update_frame(self, cap, video_label):
        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image=img)
            video_label.imgtk = imgtk
            video_label.configure(image=imgtk)
        video_label.after(10, lambda: self.update_frame(cap, video_label))

    def update_frame(self, cap, video_label):
        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image=img)
            video_label.imgtk = imgtk
            video_label.configure(image=imgtk)
        video_label.after(10, lambda: self.update_frame(cap, video_label))
    
    def reset_foto(self):
        for widget in self.frame_foto.winfo_children():
            widget.destroy()

        label_foto = tk.Label(self.frame_foto, text="Ambil Foto", font=("Georgia", 12, "bold"))
        label_foto.pack(pady=10, anchor="w")

        video_label = tk.Label(self.frame_foto)
        video_label.pack(fill="both")

        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if not cap.isOpened():
            messagebox.showerror("Error", "Camera not found or is in use.")
        else:
            self.update_frame(cap, video_label)

    def simpan_data(self):
        nama = self.entrynama.get().strip()
        instansi = self.entryasal.get().strip()
        gender = self.gender_pilihan.get()
        notelp = self.entrytelp.get().strip()
        waktu = self.entrywaktu.get()
        image = folder_path+"/"+self.unique_filename

        # Validate input
        if not (nama and instansi and gender and notelp and waktu and image):
            messagebox.showinfo(title="Info", message="Semua kolom harus diisi!")
            return

        # Connect to Database
        self.koneksi = MysqlConfig(self.master)

        # Insert query
        query = """INSERT INTO tamu (nama_tamu, asal_instansi, jenis_kelamin, notelp, waktu, foto)
                VALUES (%s, %s, %s, %s, %s, %s)"""

        print(image)
        # Execute INSERT statement
        try:
            kursor = self.koneksi.cnx.cursor()
            kursor.execute(query, (nama, instansi, gender, notelp, waktu, image))
            self.koneksi.cnx.commit()

            # Clear entry fields after successful insertion
            self.entryasal.delete(0, tk.END)
            self.entrynama.delete(0, tk.END)
            self.entrytelp.delete(0, tk.END)
            self.reset_foto()
            messagebox.showinfo(title="Sukses", message="Data Berhasil Disimpan")

        except Exception as e:
            messagebox.showerror(title='Error', message=f"Gagal menyimpan data. Error: {e}")

LoginTamu()
