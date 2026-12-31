# pra latihan logika dan komparasi

# membuat gabungan area rentang dari angka

# ++++3-----10+++++

inputUser = float(input('Beri angka kurang dari 3\natau\nlebih dari 10: '))

# ++++3------------
# Memeriksa angka kurang dari 3
isKurangDari = (inputUser < 3)
print('apakah', inputUser, 'kurang dari 3?', isKurangDari)

# ----10+++++++++++
# Memeriksa lebih dari 10
isLebihDari = (inputUser > 10)
print('apakah', inputUser, 'Lebih dari 10?', isLebihDari)

# ++++3-----10+++++
# Memeriksa angka yang ada dalam area gabungan
isCorrect = isKurangDari or isLebihDari
print('apakah', inputUser, 'ada dalam area gabungan?', isCorrect)

# ----3++++10------
# irisan

print('\n', 10*'=', '\n')
inputUser = float(input('Beri angka lebih dari 3\ndan\nkurang dari 10: '))

# ---3+++++++++++++
# Memeriksa angka lebih dari 3
isLebihDari = (inputUser > 3)
print('apakah', inputUser, 'lebih dari 3?', isLebihDari)

# ++++10-----------
# Memeriksa kurang dari 10
isKurangDari = (inputUser < 10)
print('apakah', inputUser, 'Kurang dari 10?', isKurangDari)

# ----3+++++10-----
# Memeriksa angka yang ada dalam area gabungan
isCorrect = isLebihDari and isKurangDari
print('apakah', inputUser, 'ada dalam area gabungan?', isCorrect)

# latihan logika dan komparasi
print('=====tugas=====\n', '1) ----0++++5----8++++11----\n', '2) ++++0----5++++8----11++++')

# 1) ----0++++5----8++++11----
inputUser1 = float(input('Masukan angka: '))
print('1: ', inputUser1)

# lebih dari 0
isLebihDari0 = inputUser1 > 0

# kurang dari 5
isKurangDari5 = inputUser1 < 5

# lebih dari 8
isLebihDari8 = inputUser1 > 8

# kurang dari 11
isKurangDari11 = inputUser1 < 11

# ----0++++5----8++++11----
isCorrect1 = (isLebihDari0 and isKurangDari5) or (isLebihDari8 and isKurangDari11)
print('apakah', inputUser1, 'ada dalam area positif?', isCorrect1)

# 2) ++++0----5++++8----11++++
inputUser2 = float(input('Masukan angka: '))
print('2: ', inputUser2)

# kurang dari 0
isKurangDari0 = inputUser2 < 0

# lebih dari 5
isLebihDari5 = inputUser2 > 5

# kurang dari 8
isKurangDari8 = inputUser2 < 8

# lebih dari 11
isLebihDari11 = inputUser2 >11

# ++++0----5++++8----11++++
isCorrect2 = isKurangDari0 or (isLebihDari5 and isKurangDari8) or isLebihDari11
print('apakah', inputUser2, 'ada dalam area positif?', isCorrect2)
