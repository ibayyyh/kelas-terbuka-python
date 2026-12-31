# operasi dan manipulasi string

# 1. menyambung string (concatenate (+))
nama_pertama = "Ibay"
nama_tengah = "D"
nama_belakang = "Fame"

nama_lengkap = nama_pertama + " " + nama_tengah + "'" + nama_belakang
print(nama_lengkap)

# 2. menghitung panjang string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " = " + str(panjang))

# 3. operator untuk string

# mengecek apakah ada komponen char atau string di string

D = "D"
status = D in nama_lengkap
print(D + " ada di " + nama_lengkap + " = " + str(status))

d = "d"
status = d in nama_lengkap
print(d + " ada di " + nama_lengkap + " = " + str(status))

d = "d"
status = d not in nama_lengkap
print(d + " tidak ada di " + nama_lengkap + " = " + str(status))

# mengulang string
print("wk"*10)
print(15*"wk")

# indexing
print("indeks ke-0: " + nama_lengkap[0])
print("indeks ke-6: " + nama_lengkap[6])
print("indeks ke-(-1): " + nama_lengkap[-1])
print("indeks ke-(-2): " + nama_lengkap[-2])
print("indeks ke-[0:3]: " + nama_lengkap[0:4]) # indeks terakhir (4) tidak ikut
print("indeks ke-[3:7]: " + nama_lengkap[3:8])
print("indeks ke-[0,2,4,6,8,10]: " + nama_lengkap[0:10:2]) # 2 terakhir maksudnya longkap 2 dari indeks variabel

# item paling kecil
print("paling kecil: " + min(nama_lengkap))
# item paling besar
print("paling besar: " + max(nama_lengkap))

# ASCII code adalah besaran nilai yang diberikan komputer untuk tiap karakter
ascii_code = ord(" ")
print("ASCII code untuk spasi adalah " + str(ascii_code))
data = 117
print("char untuk ASCII 117 adalah " + chr(data))

# 4. operator dalam bentuk methods

data = "otong surotong pararotong"
jumlah = data.count("o")
print("jumlah o dalam data = " + str(jumlah))

## merubah case dari string

# merubah semua ke uppercase

salam = "bro!"
print("normal = " + salam)
upper = salam.upper()
print("upper = " + upper)

# merubah semua ke lowercase

alay = "aKu KeCe AbieezZZZZzzZzzz"
print("normal = " + alay)
lower = alay.lower()
print("lower = " + lower)

## pengecekan dengan isX method

# contoh pengecekan
salam2 = "sist"
isLower = salam2.islower() # hasilnya boolean
print(salam2 + "is lower = " + str(isLower)) # karena hasil islower boolean, cast ke str dulu
isUpper = salam2.isupper()
print(salam2 + "is upper = " + str(isUpper))

# isalpha() untuk cek semua huruf
# isalnum() untuk cek semua huruf dan angka
# isdecimal() untuk cek semua angka saja
# isspace() untuk cek spasi, tab, newline
# istitle() untuk cek semua kata kapital
# isetc()

judul = "It Is Okay Not To Be Orkay"
cek_judul = judul.istitle() # hasil boolean
print(judul + "is title = " + str(cek_judul)) # harus di cast ke str

judul2 = "It's Okay Not To Be Orkay" # karena It's = It is
cek_judul = judul2.istitle() # hasil boolean 
print(judul2 + "is title = " + str(cek_judul)) # judul harus kapital semua

## cek komponen startswith() endswith()
cek_start = "Sangjangnim Oppa".startswith("Sangjangnim")
cek_start2 = "Sangjangnim Oppa".startswith("sangjangnim")
print("start = " + str(cek_start))
print("start = " + str(cek_start2))

cek_end = "sangjangnim Oppak".endswith("Oppak")
cek_end2 = "sangjangnim Oppak".endswith("Oppa")
print("end = " + str (cek_end))
print("end = " + str (cek_end2))

## penggabungan komponen join() split()
pisah = ['aku', 'sayang', 'kamu']
gabungan = ' '.join(pisah)
print(pisah)
print(gabungan)

gabung = "aku sayang kamu"
print(gabung)
print(gabung.split(' '))

## alokasi karakter rjust(), ljust(), center()

kanan = "kanan".rjust(10)
print("'" + kanan + "'")

kiri = "kiri".ljust(10)
print("'" + kiri + "'")

tengah = "tengah".center(10)
print("'" + tengah + "'")

tengah = "tengah".center(20,":") # nambahin : di karakter kosongnya
print("'" + tengah + "'")

# menghapus tanda selain kata strip()
tengah = "tengah".strip(":") # hapus semua di karakter kosongnya
print("'" + tengah + "'")