# data yang dimasukan pasti string

data = input('masukan data:')
print('data =', data, 'tipe =', type(data))

# jika kita ingin mengambil integer, maka
angka1 = int(input('masukan angka bulat:'))
angka2 = float(input('masukan angka desimal:'))

print('data =', angka1, 'tipe =', type(angka1))
print('data =', angka2, 'tipe =', type(angka2))

# sekarang gimana kalau boolean?
biner = bool(int(input('masukan nilai boolean:')))
print('data =', biner, 'tipe =', type(biner))