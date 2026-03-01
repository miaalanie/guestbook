import mysql.connector #konektor untuk mengimport database di mysql
import tkinter as tk

class MysqlConfig:
    def __init__(self, master):
        self.connect_to_database()

    def connect_to_database(self):
        #alamat mysql
        host = 'localhost'
        #nama pengguna mysql
        user = 'root'
        #password mysql, kalo ada..
        password = ''
        #nama database yang digunakan
        database = 'BukuTamu'

        try :
            #variabel cnx(bisa bebas apa aja namanya ma..), isinya memanggil function mysql connector
            self.cnx = mysql.connector.connect(user=user, password=password, host=host, database=database)
            #jika berhasil connect maka akan mem-print ini..
            print("Connected to database!")
        except mysql.connector.Error as err : #pake alias err supaya lebih ringkas aja..
            #jika gagal, maka akan ada hasil cetak kesalahannya apa
            print(f"Something went wrong: {err}")

            
