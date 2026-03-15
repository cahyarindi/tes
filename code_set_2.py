"""
Nama File : code_set_2.py
Tujuan : untuk mengecek apakah angka berada pada rentan 0 sampai 100

Fitur : 
-menerima input angka
- memeriksa angka apakah valid
-mengembalikan nilai true atau false

identitas :
Nama : Cahya Rindi Arouffeti
Npm :25782035
kelas : TRI 2B

Tanggal pembaruan terakhir : 15 maret 2026
"""
def check (n):
"""
   memeriksa sebuah angka apakah berada dalam rentan valid

   fungsi ini menentukan apakah nilai angka lebih besar 
   dari 0 dan lebih kecil 100

   paremeter
   ---------
   n = int atau float
       angka diperiksa 

   nilai kembalian 
   ---------------
   bool 
       mengembalikan true jika 0 < n < 100
       mengembalikan false jika tidak memenuhi kondisi



pemanggilan fungsi 
------------------
>>> check (50)
true
>>> check (130)
false
"""          

    if n is not None:
        if n > 0:
            if n < 100:
                return True
    return False


print(check(50))
