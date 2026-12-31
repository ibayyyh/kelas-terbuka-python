# opearasi yang dapat dilakukan dengan penyingkatan
# operasi ditambah dengan assignment

a = 5
print('nilai a = ', a)

a += 1 # artinya a = a + 1
print('nilai a += 1 =', a)

a -= 2 # artinya a = a - 2
print('nilai a -= 2 =', a)

a *= 5 # artinya a = a * 5
print('nilai a *= 5 =', a)

a /= 2 # artinya a = a / 2
print('nilai a /= 2 =', a)

# operasi modulus
b = 10
print('\nnilai b =', b)
b %= 3 # artinya b = b % 3
print('nilai b %= 3 =', b)

# operasi floor division
b = 10
print('\nnilai b =', b)
b //= 3 # artinya b = b // 3
print('nilai b //= 3 =', b)

# operasi pangkat
a = 5
print('nilai a = ', a)
a **= 3 # artinya a = a ** 3
print('nilai a **= 3 =', a)

# operasi bitwise
# OR
print('=====OR=====')
c = True
print('\nnilai c =', c)
c |= False
print('nilai c |= False =', c)

c = False
print('nilai c =', c)
c |= False
print('nilai c |= False =', c)

# AND
print('=====AND=====')
c = True
print('\nnilai c =', c)
c &= False
print('nilai c &= False =', c)

c = True
print('nilai c =', c)
c &= True
print('nilai c &= True =', c)

# XOR
print('=====XOR=====')
c = True
print('\nnilai c =', c)
c ^= False
print('nilai c ^= False =', c)

c = True
print('nilai c =', c)
c ^= True
print('nilai c ^= True =', c)

# shifts
d = 0b0100
print('\nnilai d =', format(d, '04b'))
d >>= 2
print('nilai d >>= 2 =', format(d, '04b'))
d <<= 1
print('nilai d <<= 1 =', format(d, '04b'))