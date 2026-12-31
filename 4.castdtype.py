# casting: merubah tipe data a ke tipe data b

data_int = 1
data_int2 = 0
print("data = ", data_int, "tipe = ", type(data_int))

# contoh int -> float
data_float = float(data_int)
print("data = ", data_float, "tipe = ", type(data_float))

# contoh int -> string
data_string = str(data_int)
print("data = ", data_string, "tipe = ", type(data_string))

# contoh int -> boolean. akan bernilai False jika = 0, lainnya True
data_boolean = bool(data_int)
print("data = ", data_boolean, "tipe = ", type(data_boolean))

data_boolean = bool(data_int2)
print("data = ", data_boolean, "tipe = ", type(data_boolean))
""" catatan:
1. int dan float harus angka supaya bisa di casting
2. boolean variabelnya harus memuat sesuatu supaya True """