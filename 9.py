print("====jenis pelanggan====")
print("1 = member")
print("2 = non member")
print("======================")

kode = int(input("masukan diskon member: "))

match kode:
         case 1:
            print("1 = member")
         case 2:
            print("2 = non member")
         case _:
            print("tidak mendapatkan diskon")

k = int(input("masukan nominal belanja: "))

match kode:
    case 1:
        if k >= 100000:
          print("selamat, anda mendapatkan diskon 10%")
        else:
          print("maaf, anda tidak dapat diskon")
    case 2:
        if k >= 100000:
          print("selamat, anda mendapatkan diskon 5%")
        else:
         print("maaf, anda tidak dapat diskon")