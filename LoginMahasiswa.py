import tkinter as tk
from PIL import Image, ImageTk
from tkinter.ttk import Combobox
from datetime import datetime
from tkinter import messagebox
from MysqlConfig import MysqlConfig
from Registrasi import Registrasi
import cv2
import io
import os
import customtkinter as ctk

#============================================================================================================================================================
class LoginMahasiswa():
    def __init__(self,master):
        self.master = master
        self.master.title("Kehadiran Mahasiswa")
        self.master.configure(bg="dark orange")

        self.atur_layar()
        self.bagian_kiri()
        self.kotak_absen()
        self.master.mainloop()

#===============================================================================================================================================
    def atur_layar(self):
        self.lebarscreen = self.master.winfo_screenwidth()
        self.tinggiscreen = self.master.winfo_screenheight()

        self.lebarlayar = 1000
        self.tinggilayar= 600

        self.x = (self.lebarscreen - self.lebarlayar) // 2
        self.y = (self.tinggiscreen - self.tinggilayar) // 2

        self.master.geometry(f"{self.lebarlayar}x{self.tinggilayar}+{self.x}+{self.y}")

#================================================================================================================================================
    def bagian_kiri(self):
        #frame untuk logo dan label
        self.frame_kiri = tk.Frame(self.master, bg="dark orange")
        self.frame_kiri.place(relx=0, rely=0.05, relwidth=0.2, relheight=0.4)

        #menampilkan  logo politeknik
        logo1 = Image.open("image/polikami-logo.png")
        width, height = logo1.size
        new_width = 100
        new_height = int(height * (new_width/width))
        logo1 = logo1.resize((new_width, new_height))

        self.logopoltek = ImageTk.PhotoImage(logo1)

        icon1 = tk.Button(self.frame_kiri, image=self.logopoltek, bg="dark orange", bd=0)
        icon1.pack(ipady=20)

        #nampilin label 
        labelKiri = tk.Label(self.frame_kiri, text="Politeknik Sukabumi", font=("Georgia", 12, "bold"), fg="white", bg="dark orange" )
        labelKiri.pack()
        
        labelKiri2 = tk.Label(self.frame_kiri, text="Selamat Datang", font=("Comic San MS", 18), fg="white", bg="dark orange" )
        labelKiri2.pack(pady=20)


#==========================================================================================================================================================================
    def kotak_absen(self):
        # Frame utama untuk kotak absen
        self.frame_kotak = tk.Frame(self.master, padx=20, pady=20)
        self.frame_kotak.place(relx=0.24, rely=0.1, relwidth=0.74, relheight=0.8)

        # Label judul daftar hadir mahasiswa
        labeljudul = tk.Label(self.frame_kotak, text="Daftar Hadir Mahasiswa", font=("Georgia", 18, "bold"), fg="OrangeRed3")
        labeljudul.place(relx=0.1, rely=0.05)

        self.form_Mahasiswa()
        #membuat button submit isi data
        self.btnselesai = ctk.CTkButton(self.frame_kotak, text="Selesai", font=("Georgia", 12, "bold"), fg_color="dark orange", text_color="white")
        self.btnselesai.place(relx=0.1, rely=0.85)

        self.ambil_foto()
        #membuat button capture foto
        self.btnfoto = ctk.CTkButton(self.frame_kotak, text="Ambil Gambar", font=("Georgia", 12, "bold"), fg_color="dark orange", text_color="white")
        self.btnfoto.place(relx=0.52, rely=0.85)

        btn_back = ctk.CTkButton(self.frame_kotak, text="Back to Registrasi",font=("Georgia", 12, "bold"), fg_color="dark orange", text_color="white", command=self.back_to_registrasi)
        btn_back.place(relx=0.80, rely=0.85)
        
        
    def back_to_registrasi(self):
        self.master.destroy()
        root = tk.Tk()
        app = Registrasi(root)
        root.mainloop()


    def form_Mahasiswa(self):
        #==================== frame untuk form input ==============================
        self.frame_form = tk.Frame(self.frame_kotak)
        self.frame_form.place(relx=0.1, rely=0.2, relwidth=0.35, relheight=0.6)

        #membuat label judul
        labeljudul = tk.Label(self.frame_form, text="Isi Data", font=("Georgia", 12, "bold"))
        labeljudul.grid(column=0, row=0, pady=10, sticky="sw")

        #membuat label dan entry nim
        labelnim = tk.Label(self.frame_form, text="NIM", font=("Georgia", 12),)
        labelnim.grid(column=0, row=1, pady=8, sticky="w")
        self.entrynim = tk.Entry(self.frame_form, font=("Georgia", 12), validate="key")
        self.entrynim.config(validatecommand=(self.frame_form.register(self.hanya_angka), "%P"))
        self.entrynim.grid(column=1, row=1, pady=8, padx=5)

        #membuat label dan entry nama
        labelnama = tk.Label(self.frame_form, text="Nama", font=("Georgia", 12))
        labelnama.grid(column=0, row=2, pady=8, sticky="w")
        self.entrynama = tk.Entry(self.frame_form, font=("Georgia", 12))
        self.entrynama.grid(column=1, row=2, pady=8, padx=5)

        #============================ MEMBUAT LABEL DAN COMBOBOX =================================================
        labelprodi = tk.Label(self.frame_form, text="Prodi", font=("Georgia", 12))
        labelprodi.grid(column=0, row=3, pady=8, sticky="w")
        # Daftar pilihan untuk Combobox
        self.pilihan = ["Teknik Komputer", "Teknik Mesin", "Teknik Sipil", "Administrasi Bisnis", "Bisnis Digital"]
        self.comboprodi = Combobox(self.frame_form,values=self.pilihan, font=("Georgia", 10), state="readonly")
        self.comboprodi.current(0)
        self.comboprodi.grid(column=1, row=3, pady=8, padx=5)

        #membuat label tahun angkatan
        labelangkatan = tk.Label(self.frame_form, text="Angkatan", font=("Georgia", 12))
        labelangkatan.grid(column=0, row=4, pady=8, sticky="w")
        # Daftar pilihan angkatan menggunakan combobox
        self.pilihanakt = ["Angkatan 2021", "Angkatan 2022", "Angkatan 2023"]
        self.comboakt = Combobox(self.frame_form, values=self.pilihanakt, font=("Georgia", 10), state="readonly")
        self.comboakt.current(0)
        self.comboakt.grid(column=1, row=4, pady=8, padx=5)

        #membuat label dan radiobutton gender
        labelgender = tk.Label(self.frame_form, text="Gender", font=("Georgia", 12))
        labelgender.grid(column=0, row=5, pady=8, sticky="w")
        self.gender_pilihan = tk.StringVar(value="Laki-laki")
        self.gender1 = tk.Radiobutton(self.frame_form, text="Laki-laki", variable=self.gender_pilihan, value="Laki-laki",  font=("Georgis 11"))
        self.gender2 = tk.Radiobutton(self.frame_form, text="Perempuan", variable=self.gender_pilihan, value="Perempuan",  font=("Georgis 11") )
        self.gender1.grid(column=1, row=5, pady=8, padx=5, sticky=tk.W)
        self.gender2.grid(column=1, row=5, pady=8, padx=5, sticky=tk.E)

        # membuat label dan entry waktu
        labelwaktu = tk.Label(self.frame_form, text="Waktu", font=("Georgia", 12))
        labelwaktu.grid(column=0, row=6, pady=8, sticky="w")
        self.entrywaktu = tk.Entry(self.frame_form, font=("Georgia", 12))
        self.entrywaktu.grid(column=1, row=6, pady=8, padx=5)
        self.update_time()
        
    def ambil_foto(self):
        self.frame_foto = tk.Frame(self.frame_kotak)
        self.frame_foto.place(relx=0.52, rely=0.19, relwidth=0.4, relheight=0.6)

        label_foto = tk.Label(self.frame_foto, text="Ambil Foto", font=("Georgia", 12, "bold"))
        label_foto.pack(pady=10, anchor="w")

        video_label = tk.Label(self.frame_foto)
        video_label.pack(fill="both")

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Camera not found")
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


#=======================================================================================================================================================================
    # Di dalam class LoginMahasiswa, tambahkan method untuk menyimpan foto ke direktori dan path-nya ke database
    def simpan_foto_ke_database(self):
        nim = self.entrynim.get().strip()
        foto_path = os.path.join('photos', f"{nim}.jpg")  # Path file foto yang akan disimpan

        # Konversi foto ke JPEG dan simpan ke file
        if not os.path.exists('photos'):
            os.makedirs('photos')

        ret, frame = self.cap.read()
        if ret:
            cv2.imwrite(foto_path, frame)

            # Simpan path foto ke dalam database
            self.simpan_path_foto_ke_database(foto_path)

            # Tampilkan foto di Canvas (jika diperlukan)
            image = Image.open(foto_path)
            image = image.resize((200, 200))
            self.photo = ImageTk.PhotoImage(image)
            self.canvas_foto.create_image(0, 0, anchor='nw', image=self.photo)

    def simpan_path_foto_ke_database(self, foto_path):
        nim = self.entrynim.get().strip()
        nama = self.entrynama.get().strip()
        prodi = self.comboprodi.get()
        gender = self.gender_pilihan.get()
        akt = self.comboakt.get()
        waktu = self.entrywaktu.get()

        # Validate input
        if not nim or not nama or not prodi or not gender or not akt or not waktu or not foto_path:
            messagebox.showinfo(title="Info", message="Semua kolom harus diisi!")
            return

        # Connect to Database
        self.koneksi = MysqlConfig(self.master)

        # Insert query with foto path
        query = """INSERT INTO mahasiswa (NIM, nama, prodi, jenis_kelamin, tahun_angkatan, waktu, simpan_foto)
                VALUES (%s, %s, %s, %s, %s, %s, %s)"""

        # Execute INSERT statement
        try:
            kursor = self.koneksi.cnx.cursor()
            kursor.execute(query, (nim, nama, prodi, gender, akt, waktu, foto_path))
            self.koneksi.cnx.commit()

            self.entrynim.delete(0, tk.END)
            self.entrynama.delete(0, tk.END)
            messagebox.showinfo(title="Success", message="Data Berhasil Disimpan")

        except Exception as e:
            messagebox.showerror(title='Error', message=f"Gagal menyimpan data, error: {e}")


#==========================================================================================================================================================================================
    def update_time(self):
        now = datetime.now().strftime("%H:%M:%S")
        self.entrywaktu.configure(state="normal") 
        self.entrywaktu.delete(0, tk.END)
        self.entrywaktu.insert(0, now)
        self.entrywaktu.configure(state="readonly") 
        self.master.after(1000, self.update_time)

    def hanya_angka(self, string_input):
        # Fungsi validasi agar hanya menerima input angka pada Entry NIM
        if string_input.isdigit() or string_input == "":
            return True
        else:
            return False
        
# LoginMahasiswa()
if __name__ == "__main__":
    master = tk.Tk()
    app = LoginMahasiswa(master)
    master.mainloop()