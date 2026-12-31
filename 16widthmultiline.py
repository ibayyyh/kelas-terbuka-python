# width and multiline

# data 

data_nama = "ibay hasan"
data_umur = 22
data_tinggi = 165
data_nomor_sepatu = 41

# string standar
data_string = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu = {data_nomor_sepatu}"
print("data string".center(21,"="))
print(data_string)

# string multiline (dengan menggunakan enter, newline, \n)
data_string = f"nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"
print("\n"+"data string".center(21,"="))
print(data_string)

# string multiline (kutip triplets)
data_string = f"""nama = {data_nama}
umur = {data_umur}
tinggi = {data_tinggi}
sepatu = {data_nomor_sepatu}
"""
print("\n"+"data string".center(21,"="))
print(data_string)

# mengatur lebar
data_nama = "ibay"
data_string = f"""
nama   = {data_nama:>5}
umur   = {data_umur:>5}
tinggi = {data_tinggi:>5}
sepatu = {data_nomor_sepatu:>5}
"""

# :>5 digunakan untuk merapikan format string ke semping
print("\n"+"data string".center(21,"="))
print(data_string)