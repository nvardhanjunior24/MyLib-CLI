import json
import time
class UlangProgram(Exception):
    pass

# Mengambil data dari database=================================================================================================
def muat_data(nama_file):
    with open(nama_file, "r", encoding="utf-8") as file:
        return json.load(file)
    
database_Buku = muat_data("Buku_database.json")
database_Pengguna = muat_data("Pengguna_database.json")
database_Admin = muat_data("Admin_database.json")
database_Dipinjam = muat_data("buku_dipinjam.json")
database_blacklist = muat_data("pengguna_blacklist.json")

# Fungsi Semua Role============================================================================================================
def loginAsAdmin():
    menampilkan_fitur()
    pilih_fitur = jeda_input("Pilih Fitur berdasarkan nomor urut: ")
    if pilih_fitur == "1":
        menambahkan()
    elif pilih_fitur == "2":
        menghapus()
    elif pilih_fitur == "3":
        blokir_pengguna()
    elif pilih_fitur == "4":
        menampilkan()
    elif pilih_fitur == "5":
        print("Cari Buku Berdasarkan:\n1. Judul Buku\n2. Nomor Seri Buku")
        mencari()
        tanyaLagi()
    else:
        print("Maaf nomor tidak valid")
        jeda_input(1)
        loginAsAdmin()
        return

def loginAsUser():
    menampilkan_fitur()
    pilih_fitur = jeda_input("Pilih Fitur berdasarkan nomor urut: ")
    if pilih_fitur == "1":
        menampilkan()
    elif pilih_fitur == "2":
        print("Cari Buku Berdasarkan:\n1. Judul Buku\n2. Nomor Seri Buku")
        mencari()
        tanyaLagi()
    elif pilih_fitur == "3":
        meminjam()
    else:
        print("Maaf nomor tidak valid")
        jeda_input(1)
        loginAsUser()
        return
        
def loginAsGuest():
    menampilkan_fitur()
    pilih_fitur = jeda_input("Pilih Fitur berdasarkan nomor urut: ")
    if pilih_fitur == "1":
        menampilkan()
    elif pilih_fitur == "2":
        print("Cari Buku Berdasarkan:\n1. Judul Buku\n2. Nomor Seri Buku")
        mencari()
        tanyaLagi()
    elif pilih_fitur == "3":
        print("Mohon Maaf fitur Peminjaman Hanya tersedia Untuk Pengguna yang sudah login")
        pilihan = jeda_input("Apakah Anda ingin membuat Akun Pengguna? (Y/N): ")
        if pilihan == "Y" or pilihan == "y":
            pengguna_baru()
        elif pilihan == "N" or pilihan == "n":
            tanyaLagi()
        else:
            print("Maaf Input tidak valid")
            jeda_input(1)
            loginAsGuest()
            return
    else:
        print("Maaf nomor tidak valid")
        jeda_input(1)
        loginAsGuest()
        return

# Fungsi Semua Fitur Utama=====================================================================================================
def menambahkan():
    print("Pilih Menu Penambahan Buku\n1. Tambah Buku Baru\n2. Tambah Buku yang Dikembalikan")
    pilih_menu = jeda_input("Masukkan Nomor Urut Menu: ")
    if pilih_menu == "1":
        ditambahkan = False
        genre = menampilkan_genre()
        pilih_genre = jeda_input("Masukkan nomor genre yang ingin ditambah bukunya! ")
        for i in range(len(genre)):
            if pilih_genre == str(i+1):
                buku_baru = inputBuku()
                if buku_baru == None:
                    menambahkan()
                    return
                database_Buku[genre[i]].append(buku_baru)
                print("Buku Berhasil Ditambahkan!")
                ditambahkan = True
                break
        if ditambahkan == False:
            print("Nomor Tidak Valid!")
            jeda_input(1)
            menambahkan()
            return
    elif pilih_menu == "2":
        no_seri_kembali = jeda_input("Masukkan 4 digit Nomor Seri Buku yang Dikembalikan: ")
        data_pinjaman = None
        for item in database_Dipinjam:
            if item[0]["nomor_seri"] == no_seri_kembali:
                data_pinjaman = item
                break
        if data_pinjaman == None:
            print("Maaf buku dengan Nomor Seri Tersebut tidak pernah dipinjam!")
            tanyaLagi()
            return
        buku_pinjaman = data_pinjaman[0]
        genre = menampilkan_genre()
        pilih_genre = jeda_input("Masukkan Nomor Urut Genre untuk mengembalikan Buku ke Katalog: ")
        isGenre = None
        for i in range(len(genre)):
            if pilih_genre == str(i+1):
                database_Buku[genre[i]].append(buku_pinjaman)
                isGenre = database_Buku[genre[i]]
                break
        if isGenre == None:
            print("Maaf Tidak ada genre dengan Nomor Tersebut")
            jeda_input(1)
            menambahkan()
            return
        database_Dipinjam.remove(data_pinjaman)
        print(f"Buku yang dipinjam oleh {data_pinjaman[2]["nama_asli"]} dengan Judul {buku_pinjaman["judul"]} Berhasil dikembalikan!")
    else:
        print("Pilihan menu tidak valid!")
        menambahkan()
        return
    kirimKeJSON()
    tanyaLagi()

def menghapus():
    genre = menampilkan_genre()
    pilih_genre = jeda_input("Masukkan nomor genre yang ingin dihapus bukunya! ")
    ditemukan = False
    for i in range(len(genre)):
        if pilih_genre == str(i+1):
            target_buku = jeda_input("Masukkan nomor seri Buku Yang ingin dihapus (4 digit): ")
            for buku in database_Buku[genre[i]]:
                if buku["nomor_seri"] == target_buku:
                    database_Buku[genre[i]].remove(buku)
                    ditemukan = True
                    print(f"Buku dengan judul {buku["judul"]} Berhasil Dihapus!")
                    break
        if ditemukan == True:
            break
    if ditemukan == False:
        print("Maaf Buku gagal Ditemukan")
        jeda_input(1)
        menghapus()
        return
    kirimKeJSON()
    tanyaLagi()

def blokir_pengguna():
    username = jeda_input("Masukkan nama Pengguna yang ingin diblokir: ")
    ditemukan = False
    for akun in database_Pengguna:
        if akun["username"] == username:
            database_blacklist.append(akun)
            database_Pengguna.remove(akun)
            ditemukan = True
            print(f"Akun dengan nama {akun["username"]} berhasil ditemukan dan diblokir")
            kirimKeJSON()
            break
    if ditemukan == False:
        print("Maaf pengguna tidak berhasil ditemukan")
    tanyaLagi()

def menampilkan():
    print("Tampilkan Berdasarkan :\n1. Tampilkan Semua Buku\n2. Tampilkan berdasarkan Genre")
    pilih_menu = jeda_input("Pilih menu berdasarkan nomor urut: ")
    if pilih_menu == "1":
        for genre in database_Buku:
            print(f"\n=== {genre} ===")
            for i in range(len(database_Buku[genre])):
                print(f"{i+1}. {database_Buku[genre][i]["judul"]} ({database_Buku[genre][i]["nomor_seri"]})")
    elif pilih_menu == "2":
        genre = menampilkan_genre()
        pilih_genre = jeda_input("Pilih Genre berdasarkan nomor: ")
        genre_terpilih = None
        for i in range(len(genre)):
            if pilih_genre == str(i+1):
                genre_terpilih = genre[i]
                break
        if genre_terpilih == None:
            print("Maaf genre Tidak ada")
            jeda_input(1)
            menampilkan()
            return
        print(f"=== {genre_terpilih} ===")
        for j in range(len(database_Buku[genre_terpilih])):
            print(f"{j+1}. {database_Buku[genre_terpilih][j]["judul"]} ({database_Buku[genre_terpilih][j]["nomor_seri"]})")
    else:
        print("Maaf Menu Tidak Tersedia")
        jeda_input(1)
        menampilkan()
        return
    tanyaLagi()

def mencari():
    pilihan = jeda_input("Masukkan Nomor urut Menu: ")
    ditemukan = False
    if pilihan == "1":
        target_judul = jeda_input("Masukkan Judul Buku yang ingin dicari: ")
        for genre, daftar_buku in database_Buku.items():
            for buku in daftar_buku:
                if buku["judul"].lower() == target_judul.lower():
                    print(f"Buku telah ditemukan dari genre {genre}!")
                    print(f"Judul : {buku["judul"]}")
                    print(f"Nomor Seri : {buku["nomor_seri"]}")
                    print(f"Jenis Buku : {buku["jenis_buku"]}")
                    print(f"Penerbit : {buku["penerbit"]}")
                    print(f"Tahun Terbit : {buku["tahun_terbit"]}")
                    ditemukan = True
                    return buku
        if ditemukan == False:
            print("Maaf Buku Tidak Berhasil Ditemukan")
            return None
    elif pilihan == "2":
        target_seri = str(jeda_input("Masukkan Nomor Seri Buku yang ingin dicari: (4 digit) "))
        for genre, daftar_buku in database_Buku.items():
            for buku in daftar_buku:
                if buku["nomor_seri"] == target_seri:
                    print(f"Buku telah ditemukan dari genre {genre}!")
                    print(f"Judul : {buku["judul"]}")
                    print(f"Nomor Seri : {buku["nomor_seri"]}")
                    print(f"Jenis Buku : {buku["jenis_buku"]}")
                    print(f"Penerbit : {buku["penerbit"]}")
                    print(f"Tahun Terbit : {buku["tahun_terbit"]}")
                    ditemukan = True
                    return buku
        if ditemukan == False:
            print("Maaf Buku Tidak Berhasil Ditemukan")
            return None
    else:
        print("Maaf Menu Tidak Tersedia")
        jeda_input(1)
        mencari()
        return

def meminjam():
    print("Cari Buku yang ingin Dipinjam Berdasarkan:\n1. Judul Buku\n2. Nomor Seri Buku")
    target_buku = mencari()
    if target_buku == None:
        tanyaLagi()
        return
    nama_asli = jeda_input("Masukkan Nama Asli Anda: ")
    nik = jeda_input("Masukkan NIK Anda: ")
    alamat = jeda_input("Masukkan Alamat lengkap Anda: ")
    try:
        durasi = int(jeda_input("Berapa Hari Anda meminjam? (Masukkan Angka): "))
    except ValueError:
        print("Durasi Harus Berupa Angka")
        jeda_input(1)
        meminjam()
        return
    identitas_user = {
        "nama_asli" : nama_asli,
        "NIK" : nik,
        "alamat" : alamat,
        "durasi" : f"{durasi} Hari"
    }
    database_Dipinjam.append([target_buku, "Dipinjam Oleh: ", identitas_user])
    sudah_dihapus = False
    for genre, daftar_buku in database_Buku.items():
        for buku in daftar_buku:
            if buku["nomor_seri"] == target_buku["nomor_seri"]:
                daftar_buku.remove(buku)
                sudah_dihapus = True
                break
        if sudah_dihapus == True:
            print("Buku Telah Berhasil Dipinjam! ")
            break
    kirimKeJSON()
    tanyaLagi()

# Fungsi-Fungsi Lainnya========================================================================================================
def menampilkan_fitur():
    fitur = ["Menambahkan Buku", "Menghapus Buku", "Blokir Pengguna", "Menampilkan Buku", "Mencari Buku", "Meminjam Buku"]
    print("Menampilkan daftar fitur: ")
    if role == "Admin":
        del fitur[5]
        for i in range(len(fitur)):
            print(f"{i+1}. {fitur[i]}")
    else:
        del fitur[0:3]
        for i in range(len(fitur)):
            print(f"{i+1}. {fitur[i]}")

def login(daftar_akun, username_input, password_input):
    berhasil_login = False
    for akun in daftar_akun:
        if akun["username"] == username_input and akun["password"] == password_input:
            berhasil_login = True
            break
    return berhasil_login

def pengguna_baru():
    print("Silahkan Membuat Akun Peminjam!") 
    username_baru = jeda_input("Masukkan nama Pengguna baru: ")
    for akun in database_Pengguna:
        if akun["username"] == username_baru:
            print("Maaf Nama Pengguna Sudah digunakan")
            print("Memulai ulang Program")
            jeda_input(1)
            raise UlangProgram()
    for akun in database_blacklist:
        if akun["username"] == username_baru:
            print("Maaf Nama Pengguna Sudah pernah diblokir")
            print("Memulai ulang Program")
            jeda_input(1)
            raise UlangProgram()
    password_baru = jeda_input("Buat Kata Sandi yang kuat: ")
    pengguna_baru = {
        "username" : username_baru,
        "password" : password_baru
    }
    database_Pengguna.append(pengguna_baru)
    kirimKeJSON()
    print("Berhasil membuat Akun!")
    print("Memulai ulang Program dan loginlah sebagai pengguna")
    jeda_input(1)
    raise UlangProgram()

def simpan_data(nama_file, data):
    with open(nama_file, "w", encoding="utf-8") as file:
        return json.dump(data, file, indent=4, ensure_ascii=False)
    
def kirimKeJSON():
    simpan_data("Buku_database.json", database_Buku)
    simpan_data("Pengguna_database.json", database_Pengguna)
    simpan_data("buku_dipinjam.json", database_Dipinjam)
    simpan_data("pengguna_blacklist.json", database_blacklist)

def tanyaLagi():
    pilihan = jeda_input("Apakah ada fitur lain yang ingin dicoba? (Y/N): ")
    if pilihan == "Y" or pilihan == "y":
        if role == "Admin":
            loginAsAdmin()
        elif role == "Peminjam":
            loginAsUser()
        elif role == "Tamu":
            loginAsGuest()
        else:
            print("error")
            print("Memulai ulang Program")
            jeda_input(1)
            raise UlangProgram()
    elif pilihan == "N" or pilihan == "n":
        print("Mengakhiri Program")
        print(garis)
        print("  Terima Kasih Sudah Menggunakan MyLib!")
        print(garis)
    else:
        print("Maaf input Tidak Valid")
        jeda_input(1)
        tanyaLagi()
        return

def menampilkan_genre():
    genre = [genre for genre in database_Buku]
    print("Daftar Genre: ")
    for i in range(len(genre)):
        print(f"{i+1}. {genre[i]}")
    return genre

def inputBuku():
    judul = jeda_input("Masukkan Judul Buku: ")
    duplikat = cek_duplikat_buku("judul", judul)
    if duplikat == True:
        print("Maaf Judul tersebut sudah ada pada buku lain")
        jeda_input(1)
        return None
    nomor_seri = jeda_input("Masukkan Nomor Seri Buku (4 digit): ")
    if not(len(nomor_seri) == 4 and nomor_seri.isdigit()):
        print("Nomor Seri Harus 4 digit angka!")
        jeda_input(1)
        return None
    duplikat = cek_duplikat_buku("nomor_seri", nomor_seri)
    if duplikat == True:
        print("Maaf Nomor seri tersebut sudah ada pada buku lain")
        jeda_input(1)
        return None
    jenis_buku = jeda_input("Masukkan Jenis Buku: ")
    penerbit = jeda_input("Masukkan Penerbit Buku: ")
    try:
        tahun_terbit = int(jeda_input("Masukkan Tahun Terbit Buku: "))
    except ValueError:
        print("Tahun Terbit Harus Berupa Angka!")
        jeda_input(1)
        return None
    input_buku = {
        "judul": judul,
        "nomor_seri": nomor_seri,
        "jenis_buku": jenis_buku,
        "penerbit": penerbit,
        "tahun_terbit": tahun_terbit
    }
    return input_buku

def cek_duplikat_buku(jenis_info, target_info):
    for daftar_buku in database_Buku.values():
        for info_buku in daftar_buku:
            if info_buku[jenis_info].lower() == target_info.lower():
                return True
    return False 

def jeda_input(prompt, jeda=0.5):
    if type(prompt) == str:
        hasil = input(prompt)
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", flush=True)
        time.sleep(jeda)
    else:
        hasil = None
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", end=" ", flush=True)
        time.sleep(jeda)
        print(".", flush=True)
        time.sleep(jeda)
    return hasil

# pembagian fitur role dan Sambutan Kepada Pengguna============================================================================
while True:
    try:
        garis = "=" * 40
        print(f"\n{garis}") 
        print("        Selamat Datang di MyLib")
        print(garis)
        peran = ["Admin", "Peminjam", "Tamu (Fitur Terbatas)"]
        print("Terdapat 3 Peran Dalam MyLib")
        for i in range(len(peran)):
            print(f"{i+1}. {peran[i]}")
        print("Login Sebagai: \n(Ketik 1 untuk Admin, 2 Peminjam, 3 Tamu, atau 4 untuk membuat akun Peminjam) ")
        role = jeda_input("Masukkan nomor 1-4: ")
        if role == "1":
            role = "Admin"
            print(f"Role yang Anda pilih adalah {role}")
            username = jeda_input("Masukkkan Nama Pengguna Admin! ")
            password = jeda_input("Masukkan Password Sebagai Admin! ")
            if login(database_Admin, username, password):
                print(f"Anda Berhsil Login Sebagai {role}")
                loginAsAdmin()
            else:
                print("Mohon Maaf Password salah")
                print("Mohon Ulangi Program")
                jeda_input(1)
                raise UlangProgram()
        elif role == "2":
            role = "Peminjam"
            print(f"Role yang Anda pilih adalah {role}")
            username = jeda_input("Masukkkan Nama Pengguna Peminjam! ")
            password = jeda_input("Masukkan Password Sebagai Peminjam! ")
            terblokir = False
            for akun in database_blacklist:
                if akun["username"] == username:
                    terblokir = True
                    break
            if terblokir == True:
                print("Maaf akun Anda sudah diblokir")
                print("Memulai Ulang Program")
                jeda_input(1)
                raise UlangProgram()
            elif login(database_Pengguna, username, password):
                print(f"Anda Berhsil Login Sebagai {role}")
                loginAsUser()
            else:
                print("Mohon Maaf Password atau Username salah")
                print("Mohon Ulangi Program")
                jeda_input(1)
                raise UlangProgram()
        elif role == "3":
            role = "Tamu"
            print(f"Anda Login Sebagai {role} dengan Fitur terbatas")
            loginAsGuest()
        elif role == "4":
            pengguna_baru()
        else:
            print("Mohon Maaf Input tidak valid")
            print("Mengulangi Program")
            jeda_input(1)
            raise UlangProgram()
        break
    except UlangProgram:
        continue