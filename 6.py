print("====nama bulan====")
print("Januari")
print("Februari")
print("Maret")
print("April")
print("Mei")
print("Juni")
print("==================")

kode = int(input("masukan nama bulan: "))

match kode:
     case 1:
          print("Januari")
     case 2:
          print("Februari")
     case 3: 
          print("Maret")
     case 4:
          print("April")
     case 5: 
          print("Mei")
     case 6:
          print("Juni")
     case _:
          print("Bulan tidak tersedia")