# DAY 1

# program kasir minuman

# pembeli = input("masukan nama pembeli: ")
# botol = int(input("masukan jumlah botol:"))
# harga = int(input("masukan harga perbotol:"))
# uang = int(input('masukan uang yang harus dibayar:'))

# harga1 = botol*harga
# dibayar = uang - harga1
# print("uang yang kamu masukan ", uang," kembalianya ",dibayar)


# DAY 2

# String interpolation

# nama = "Arya"
# umur = 18

# # format string
# profile = f"Nama saya , {nama} umur saya {umur + 1} tahun"
# print ("format string")
# print(profile)

# # tanpa format string
# profile_lama = "nama saya ," + nama + " umur saya " +  str(umur )+ " tahun"
# print("format tanpa string")
# print (profile_lama)

# PERCABANGAN if STATEMENT

# angka = int(input("masukan angkanya:"))

# if angka >0 :
#     print ("angka positif")
# if angka <0 :
#     print ("angka negatif")
# if angka == 0:
#     print ("angka nol")


# nilai = int(input("masukan nilainya :"))

# if nilai >=60:
#     print("anda lulus")
# else :
#     print("anda tidak lulus")


# nilai = int(input("masukan nilai :"))

# if nilai >= 90:
#     print ("Grade A")
# elif nilai >= 70:
#     print ('Grade B')
# elif nilai >= 60:
#     print ('Grade C')
# elif nilai >= 50:
#     print ('Grade D')
# else :
#     print("Grade E")

# NESTED IF

# username = input("masukan Ussername: ")
# password = input ("masukan password: ")

# if username == "Arya":
#     if password == "12345":
#         print("Berhasil Login")
#         print ("Selamat Datang, Arya")
#     else:
#         print ("Password salah")
# else :
#     print ("Ussername tidak ditemukan") 


# MATCH CASE

# hari = input ("masukan hari: ")

# match hari:
#     case "senin" | "selasa" | "rabu" | "kamis" | "jumat" :
#         print ( "hari kerja")
#     case "sabtu" | "minggu" :
#         print ("hari libur kerja")
#     case _ :
#         print ("hari tidak di temukan")


# LOOPING / PERULANGAN

# x= int (input("masukan nilainya :"))

# # range(mulai, akhir, plus/minus)
# for i in range (1,x + 1):
#     print(i)

# print ("=" * 10)
# for j in range (5,-5, -2): #angka awal jumlah awal angka, tengah batas angka, angka ketiga loncatanya
#     print(j)


# WHILE

# angka = 1#int(input("masukan angka :"))

# while angka <=5:
#     print (angka)
#     angka += 1


# BREAK 

# angka_rahasia = 6

# while True :
#     tebakan = int(input("masukan angka tebakan (1-10): "))

#     if tebakan == angka_rahasia:
#         print("selamat tebakan benar")
#         break
#     else:
#         print("coba lagi")


# CONTINUE

# angka = int(input("masukan angka: "))

# for i in range(1,angka +1):
#     if i % 2==0:
#         continue
#     print(i)

# bab = 3
# sub_bab = 5

# for i in range(1,bab+1):
#     print(i)
#     for j in range(1, sub_bab + 1):
#         print(f"\t {i}.{j}")


# for i in range (1,5):
#     print("*"*i)


# DAY 3 

# LIST 
# buah = ["apel","jeruk","alpukat",["semangka"]]
# print (buah)

# buah[1] = "melon"
# print (buah)

# buah [3][0]= "pisang"
# print (buah)

# MENAMBAHKAN DAN MENGHAPUS LIST
 
# buah.append("nanas")#Menambahkan List
# print(buah)

# buah.remove("melon") #Menghapus List
# print(buah)

# buah.pop() #Menghapus Paling belakang
# print(buah)

# del buah [0] #menghapus index
# print(buah)

# buah.pop(0)
# print(buah)


 # Panjang List Lenn

# print(len(buah))

# if len (buah) >2:
#     print ("buah ready")

# buah = ["lemon","leci","kurma"]
# print(len(buah))

#Menggabungkan 2list
# angka1= [1,2,3]
# angka2= [4,5,6]
# gabungan = angka1 + angka2
# print(gabungan)

#Cek nilai apakah ada di list

# if"apel" in buah:
#     print("apel tersedia")
# else:
#     print("apel belum ada")

#Menampilkan list dengan for

# buah = ["apel","kurma","nanas"]
# print("daftar buah: ")
# for item in buah :
#     print (f"-{item}")

# #Menampilkan list dengan for dan index
# print("daftar buah: ")
# for i in range(len(buah)):
#     print(f"-{buah[i]}")

#Tuple

# ttd= (1,4,2007)
# print (f"tanggal lahir : {ttd}")

# for i in range(len(ttd)) :
#     print(ttd[i])

# Dictionary

# profil = {
#     "nama": "Arya",
#       "umur" : 20,
#       "jurusan": "SISTEM INFORMASI"
# }

# print (profil)
# print (profil["nama"])
# print (profil["umur"])
# print (profil["jurusan"])

#Menampilkan key dengan for

# for key in profil:
#     print(profil[key])

# key dan valeu dengan for

# for key, valeu in profil.items():
    # print(f"{key} : {valeu}")

# FUNCTION

# def say_hello():
#     print("hello, arya")

# say_hello()


# PARAMETER

# def greet(name, hobby = "Tdak punya hobi"):
#      text = "namanya adalah: " + name + " hobinya adalah " + hobby
#      print(text)
# greet("Arya","main bola")
# greet("tofa","voli")
# greet("akbar","galau")
# greet("rezhi",)


# def sapa(nama, umur):
#     print(f"halo, nama saya {nama} umur {umur} tahun")

# sapa ("arya", 18)
# sapa ("tofa", 5)


# Function dengan return nilai

# def luas_lingkaran (jari) :
#     pi = 3.14159
#     luas = pi * jari **2
#     return luas

# lingkaran1 = luas_lingkaran (5)
# lingkaran2 = luas_lingkaran (10)

# total= lingkaran1 + lingkaran2
# print(f"total luas kedua lingkaran : {total}")

# Default parameter
# def sapa(nama, sapaan = "halo"):
#     print(f"{sapaan},{nama}")

# sapa("Arya")
# sapa("Arya", "Hi")


# Local variabel

# def test():
#     x =10
#     print(f"nilai x: {x}")

# test()
# print(x) Error x tidak dikenali

# Global Variabel

# nama_global = "arya"
# def tampil_nama():
#     print(f"Nama: {nama_global}")

# def ubah_nama():
#     global nama_global
#     nama_global = "tofa"

# tampil_nama()
# ubah_nama ()
# tampil_nama()

# CHALLENGE

