data = "ini adalah string"
print(data)
print(type(data))

# 1. cara membuat string

'''
    1. menggunakan single quote '...'
    2. menggunakan double quote "..."
'''

data = 'menggunakan single quote'
print(data)

data = "menggunakan double quote"
print(data)

print('"halo, apa kabar?"')
print("'halo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. menggunakan tanda \

# membuat tanda ' sebgai string
print('mari salat jum\'at')
print('g\'day isn\'t it?')

# backslash
print("C:\\user\\ibay")

# tab
print("ibay \thasan, jauhan")
print("ibay \t\t\thasan, semakin jauh")

# backspace
print("ibay \bhasan, jadi deketan")

# newline
print("baris pertama.\nbaris kedua.") # LF -> line feed -> unix, macos, linux
print("baris pertama.\rbaris kedua.") # CR -> carriege return -> commodore, acorn, lisp
print("baris pertama.\r\nbaris kedua.") # CRLF -> carriege return line feed -> windows

# string literal/raw

# hati-hati 
print("C:\new folder") # akan salah path-nya

# menngunakan raw string
print(r'C:\new folder')

# multiline literal string
print('''
nama: ibay
kelas: 3 SD
''')

# multiline literal string dan raw
print('''
nama: ibay
kelas: 3 SD\new normal
website: www.ibay.com/newID
''')