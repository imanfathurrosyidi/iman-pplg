print("====kategori ujian====")
print("1 = teori")
print("2 = praktik")
print("======================")

kode = int(input("masukan kategori ujian: "))

match kode:
         case 1:
            print("1 = teori")
         case 2:
            print("2 = praktik")
         case _:
            print("Kategori ujian tidak valid")

k = int(input("masukan nilai: "))

if k >= 75:
    print("selamat, anda lulus")
else:
    print("maaf, anda belum lulus")