print("====menu minuman====")
print("es teh - 5000")
print("es jeruk - 7000")
print("kopi - 8000")
print("susu - 6000")
print("====================")

kode = int(input("masukan menu minuman: "))

match kode:
     case 1:
          print("es teh")
          print("5000")
     case 2:
          print("es jeruk")
          print("7000")
     case 3: 
          print("kopi")
          print("8000")
     case 4:
          print("susu")
          print("6000")
     case _:
          print("Minuman tidak tersedia")