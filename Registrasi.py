import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

#==============================================================================================================================================
class Registrasi():
    def __init__(self,master):
        self.master = master
        self.master.title("Registrasi Kehadiran - POLITEKNIK SUKABUMI")
        
        self.layar()
        self.panggil_frame_logo()
        self.kotak_regist()
        self.master.mainloop()

#============================================================================================================================================================================================
    def layar(self):
        self.lebarscreen = self.master.winfo_screenwidth()
        self.tinggiscreen = self.master.winfo_screenheight()

        self.lebarframe = 1400
        self.tinggiframe = 650

        self.x = (self.lebarscreen - self.lebarframe) // 2
        self.y = (self.tinggiscreen - self.tinggiframe) // 2

        self.master.geometry(f"{self.lebarframe}x{self.tinggiframe}+{self.x}+{self.y}") 
    
 #=========================================================================================================================================================================================   
    def panggil_frame_logo(self):
        #frame untuk logo dan label
        self.frame_logo = tk.Frame(self.master)
        self.frame_logo.place(relx=0.01, rely=0.02, relwidth=0.15, relheight=0.3)

        #menampilkan  logo politeknik
        logopoltek = Image.open("Images/polikami-logo.png")
        width, height = logopoltek.size
        new_width = 100
        new_height = int(height * (new_width/width))
        logopoltek = logopoltek.resize((new_width, new_height))

        self.logopoltek = ImageTk.PhotoImage(logopoltek)

        icon1 = tk.Label(self.frame_logo, image=self.logopoltek)
        icon1.pack(padx=10, pady=10)

        #nampilin label 
        labelpoltek = tk.Label(self.frame_logo, text="Politeknik Sukabumi", font=("Georgia", 12, "bold"), fg="black", )
        labelpoltek.pack(padx=10, pady=10)

    #=============================================================================================================================================================
        #frame untuk logo dan label
        self.frame_logo2 = tk.Frame(self.master)
        self.frame_logo2.place(relx=0.84, rely=0.02, relwidth=0.15, relheight=0.3)

        #menampilkan  logo tekkom
        logotekkom = Image.open("Images/polikami-logo.png")
        width, height = logotekkom.size
        new_width = 100
        new_height = int(height * (new_width/width))
        logotekkom = logotekkom.resize((new_width, new_height))

        self.logotekkom = ImageTk.PhotoImage(logotekkom)

        icon1 = tk.Button(self.frame_logo2, image=self.logotekkom, bd=0, command=self.panggil_admin)
        icon1.pack(padx=10, pady=10)

        #nampilin label 
        labeltekkom = tk.Label(self.frame_logo2, text="Teknik Komputer", font=("Georgia", 12, "bold"), fg="black", )
        labeltekkom.pack(padx=10, pady=10)

#=================================================================================================================================================================================================
    def kotak_regist(self):
        self.frame_kotak = tk.Frame(self.master, highlightbackground="darkOrange2", highlightthickness=7, bg="white")
        self.frame_kotak.place(relx=0.18, rely=0.1, relwidth=0.65, relheight=0.8)

        self.labeljudul = tk.Label(self.frame_kotak, text="Registrasi Kehadiran", font=("Georgia", 24, "bold"), bg="darkOrange2", fg="white", anchor="w")
        self.labeljudul.place(relx=0, rely=0, relwidth=1, height=60)

        #========================================================================================================================
        self.frame_button = tk.Frame(self.frame_kotak, bg="white")
        self.frame_button.place(relx=0.32, rely=0.15, relheight=0.6, relwidth=0.35)
        #========================================================================================================================
        btndosen = tk.Button(self.frame_button, text="Dosen", font=("Georgia",14), bg="dark orange", fg="white", bd=0, width=18,command=self.panggil_logindosen )
        btndosen.grid(padx=5, pady=5, column=1, row=1, sticky=tk.E+tk.W)

        btnmahasiswa = tk.Button(self.frame_button, text="Mahasiswa", font=("Georgia",14), bg="dark orange", fg="white", bd=0, width=18,command=self.panggil_loginmahasiswa )
        btnmahasiswa.grid(padx=5, pady=5, column=1, row=2, sticky=tk.E+tk.W)

        btntamu = tk.Button(self.frame_button, text="Tamu", font=("Georgia",14), bg="dark orange", fg="white", bd=0, width=18 , command=self.panggil_logintamu)
        btntamu.grid(padx=5, pady=5, column=1, row=3, sticky=tk.E+tk.W)

        #====================================================================================================================================
        logodosen = Image.open("Images/add_image.png")
        width,height = logodosen.size
        new_width = 80
        new_height = int(height * (new_width/width))
        logodosen= logodosen.resize((new_width, new_height))
        self.logodosen = ImageTk.PhotoImage(logodosen)

        logomahasiswa = Image.open("Images/add_image.png")
        width,height = logomahasiswa.size
        new_width = 80
        new_height = int(height * (new_width/width))
        logomahasiswa= logomahasiswa.resize((new_width, new_height))
        self.logomahasiswa = ImageTk.PhotoImage(logomahasiswa)

        logotamu = Image.open("Images/add_image.png")
        width,height = logotamu.size
        new_width = 80
        new_height = int(height * (new_width/width))
        logotamu= logotamu.resize((new_width, new_height))
        self.logotamu = ImageTk.PhotoImage(logotamu)

        logo1 = tk.Button(self.frame_button, image=self.logodosen, bd=0, bg="white")
        logo1.grid(pady=10, column=0, row=1)
        logo2 = tk.Button(self.frame_button, image=self.logomahasiswa, bd=0, bg="white")
        logo2.grid(pady=10, column=0, row=2)
        logo3 = tk.Button(self.frame_button, image=self.logotamu, bd=0, bg="white")
        logo3.grid(pady=10, column=0, row=3)

        # Menambahkan teks dan simbol dekoratif
        self.dekorasi()

    def dekorasi(self):
        # Teks selamat datang
        self.label_sambutan = tk.Label(self.frame_kotak, text="Selamat Datang di Registrasi Kehadiran", font=("Georgia", 16, "italic"), fg="gray25", bg="white")
        self.label_sambutan.place(relx=0.5, rely=0.85, anchor="center")

        # Garis dekoratif
        self.garis = tk.Canvas(self.frame_kotak, height=2, bg="dark orange", bd=0, highlightthickness=0)
        self.garis.place(relx=0.1, rely=0.9, relwidth=0.8)

        # Simbol di bawah garis
        self.label_simbol = tk.Label(self.frame_kotak, text="✦ ✧ ✦ ✧ ✦", font=("Georgia", 16), fg="dark orange", bg="white")
        self.label_simbol.place(relx=0.5, rely=0.92, anchor="center")
    
   

    def panggil_logindosen(self):
        self.master.destroy()
        from LoginDosen import LoginDosen
        root = tk.Tk()
        app = LoginDosen(root)
        root.mainloop()
      

    def panggil_loginmahasiswa(self):
        self.master.destroy()
        from LoginMahasiswa import LoginMahasiswa
        root = tk.Tk()
        app = LoginMahasiswa(root)
        root.mainloop()

    def panggil_logintamu(self):
        self.master.destroy()
        from LoginTamu import LoginTamu
        root = tk.Tk()
        app = LoginTamu(root)
        root.mainloop()

    def panggil_admin(self):
        self.master.destroy()
        from Admin import Admin
        root = tk.Tk()
        app = Admin(root)
        root.mainloop()

if __name__ == "__main__":
    master = tk.Tk()
    app = Registrasi(master)
    master.mainloop()
