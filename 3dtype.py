# tipe data: integer (bilangan bulat)
data_integer = 1
print(" - data : ", data_integer, "\n",
    "  bertipe : ", type(data_integer))

# tipe data: float (bilangan desimal)
data_float = 1.5
print(" - data : ", data_float, "\n",
    "  bertipe : ", type(data_float))

# tipe data: string (karakter/teks)
data_string = "boy"
print(" - data : ", data_string, "\n",
    "  bertipe : ", type(data_string))

# tipe data: biner (True/False) (boolean)
data_boolean = True
print(" - data : ", data_boolean, "\n",
    "  bertipe : ", type(data_boolean))

## tipe data khusus
# bilangan kompleks
data_complex = complex(5,6)
print(" - data : ", data_complex, "\n",
    "  bertipe : ", type(data_complex))

# tipe data dari bahasa C
from ctypes import c_double
data_c_double = c_double(10.5)
print(" - data : ", data_c_double, "\n",
    "  bertipe : ", type(data_c_double))