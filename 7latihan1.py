# latihan konversi temperatur

print("\n Pra Latihan Konversi Temperatur \n")

# Celsius
celcius = float(input('Masukkan temperatur dalam celcius: '))
print('Suhu celcius:', celcius, 'derajat celcius')

# Reamur
reamur = (4/5) * celcius
print('Suhu reamur:', reamur, 'derajat reamur')

# Fahrenheit
fahrenheit = ((9/5) * celcius) + 32
print('Suhu fahrenheit:', fahrenheit, 'derajat fahrenheit')

# Kelvin
kelvin = celcius + 273
print('Suhu kelvin:', kelvin, 'derajat kelvin')


print("\n Latihan Konversi Temperatur \n")

# Fahrenheit -> Kelvin
print('Fahrenheit -> Kelvin')

fahrenheit2 = float(input('Masukan temperatur fahrenheit:'))
kelvin2 = ((fahrenheit2 - 32) * (5/9)) + 273

print('Suhu dari Fahrenheit ', fahrenheit2, ' ke Kelvin adalah ', kelvin2)

# Kelvin -> Fahrenheit
print('Kelvin -> Fahrenheit')
kelvin3 = kelvin2
fahrenheit3 = (((kelvin3 - 273) * (9/5)) + 32)

print('Suhu dari Kelvin ', kelvin3, ' ke Fahrenheit adalah', fahrenheit3)