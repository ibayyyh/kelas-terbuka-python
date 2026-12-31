# format string

# string
# contoh generic
nama = "ibay"
format_str = f"halo {nama}"

print(format_str)

# boolean
boolean = True
format_str = f"boolean = {boolean}"
print(format_str)

# angka
angka = 2005.5
format_str = f"angka = {angka}", type(angka)
print(format_str)

# integer
angka = 15
format_str = f"integer = {angka:d}" # memastikan agar variabel bernilai integer
print(format_str)

# bilangan dengan ordo ribuan
angka = 2000000
format_str = f"jutaan = {angka:,}" # formating ribuan
print(format_str)

# bilangan desimal
angka = 2005.54321
format_str = f"desimal = {angka:.2f}" # .nf maksudnya menampilkan n digit di belakang titik desimal
print(format_str)

# menampilkan leading zero
angka = 2005.54321
format_str = f"desimal = {angka:010.3f}" # menampilkan 0 di digit terdepan dengan 10 bit yang diberikan (. juga terhitung)
print(format_str)

# menampilkan tanda + atau - di depan
angka_minus = -10
angka_plus = +10.1234
format_minus = f"minus = {angka_minus:+d}"
format_plus = f"plus = {angka_plus:+.2f}"

print(format_minus)
print(format_plus)

# formating persen
persentase = 0.045
format_persen = f"persen = {persentase:.2%}"
print(format_persen)

# melakukan operasi arimatika di dalam placeholder
harga = 10000
jumlah = 5

format_string = f"harga total = Rp.{harga * jumlah:,}"
print(format_string)

# format angka lain (binary, octal, hexadecimal)
angka = 255
format_binary = f"binary = {bin(angka)}"
format_octal = f"octal = {oct(angka)}"
format_hex = f"hex = {hex(angka)}"

print(format_binary)
print(format_octal)
print(format_hex)