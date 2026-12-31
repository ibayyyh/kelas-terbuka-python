# Date and Time ada di web "datetime python"

import datetime as dt

"""hari_ini = dt.date.today() # tanggal hari ini

print(hari_ini)
print(f"Hari ini adalah hari = {hari_ini:%A}") # untuk mengetahui hari dari tanggal variabel hari_ini

tanggal = dt.date(2004,9,8) # tanggal sesuai input dalam kurung date
print(tanggal)
print(f"Hari ini adalah hari = {tanggal:%A}") # untuk mengetahui hari dari tanggal variabel hari_ini"""

print("Silahkan masukkan tanggal, \nbulan dan tahun lahir anda!")
tanggal = int(input("Tanggal: \t: "))
bulan = int(input("Bulan \t\t: "))
tahun = int(input("Tahun \t\t: "))

tanggal_lahir = dt.date(tahun,bulan,tanggal)
print(f"Tanggal lahir anda adalah: {tanggal_lahir}")

hari_ini = dt.date.today()
print(f"Hari ini tanggal: {hari_ini}")
umur_hari = hari_ini - tanggal_lahir
umur_tahun = umur_hari.days // 365
umur_bulan = (umur_hari.days % 365) // 30

print(f"Anda lahir hari: {tanggal_lahir:%A}")
print(f"Umur anda adalah: {umur_tahun} tahun, {umur_bulan} bulan")