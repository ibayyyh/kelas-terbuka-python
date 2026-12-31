print("Hello world")
print("How are you?")
a = 10
print(a)

# ini adalah comment

""" ini juga comment
dan bisa ke bawah gini 
terus kalau mau pindahin baris ke atas atau bawah bisa klik alt + up atau alt + down"""

""" cara kerja python itu source code -> interpreter -> terminal -> output,
sedangkan kalau bahasa lain itu source code -> compiler -> executable (.exe) -> terminal -> output.
cuma python bisa juga lakuin compile lewat bytecode,
tapi itu bukan cara kerja pyhton yang asli."""

""" cara compile python:
1. buka terminal,
2. ketik python -m py_compile main.py
3. nanti akan muncul folder __pycache__ di folder yang sama dengan main.py
4. di dalam folder __pycache__ akan ada file main.cpython-3**.pyc
5. file .pyc itu adalah hasil compile python, tapi bukan executable (.exe)
6. di terminal buka folder __pycache__ dengan perintah cd __pycache__
7. jalankan file .pyc dengan perintah python main.cpython-3**.pyc
8. nanti akan muncul output yang sama dengan jalankan file main.py langsung"""

""" faktanya, menggunakan compile akan mempercepat proses eksekusi program.
ini bermanfaat jika kita menjalankan program yang besar dan kompleks."""