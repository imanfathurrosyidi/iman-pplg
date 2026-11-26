print("===FILM BIOSKOP ===")

usia = int(input("Masukkan usia pengunjung: "))

if usia >= 17:
    print("Genre Film:")
    print("1. Horor")
    print("2. Komedi")
    print("3. Keluarga")
    print("4. Aksi")

    genre = input("Pilih genre film: ")

    match genre:
        case "horor":
            print("1. Horor Indonesia")
            print("2. Horor Luar Negeri")
            pilihan = input("Pilih jenis film: ")

            if pilihan == "1":
                film = "Horor Indonesia"
            elif pilihan == "2":
                film = "Horor Luar Negeri"
            else:
                film = "Pilihan tidak tersedia"

        case "komedi":
            print("1. Komedi Indonesia")
            print("2. Komedi Luar Negeri")
            pilihan = input("Pilih jenis film: ")

            if pilihan == "1":
                film = "Komedi Indonesia"
            elif pilihan == "2":
                film = "Komedi Luar Negeri"
            else:
                film = "Pilihan tidak tersedia"

        case "keluarga":
            print("1. Keluarga Indonesia")
            print("2. Keluarga Luar Negeri")
            pilihan = input("Pilih jenis film: ")

            if pilihan == "1":
                film = "Keluarga Indonesia"
            elif pilihan == "2":
                film = "Keluarga Luar Negeri"
            else:
                film = "Pilihan tidak tersedia"

        case "aksi":
            print("1. Hollywood")
            print("2. Indonesia")
            print("3. Bollywood")
            pilihan = input("Pilih jenis film: ")

            if pilihan == "1":
                film = "Film Hollywood"
            elif pilihan == "2":
                film = "Film Indonesia"
            elif pilihan == "3":
                film = "Film Bollywood"
            else:
                film = "Pilihan tidak tersedia"

        case _:
            film = "Pilihan tidak tersedia"

else:
    print("Jenis Film Animasi:")
    print("1. Animasi 2 Dimensi")
    print("2. Animasi 3 Dimensi")

    animasi = input("Pilih jenis animasi: ")

    match animasi:
        case "1":
            print("Pilihan Film:")
            print("1. Naruto")
            print("2. One Piece")
            pilihan = input("Pilih film: ")

            if pilihan == "1":
                film = "Naruto"
            elif pilihan == "2":
                film = "One Piece"
            else:
                film = "Pilihan tidak tersedia"

        case "2":
            print("Pilihan Film:")
            print("1. Nemo")
            print("2. Kungfu Panda")
            pilihan = input("Pilih film: ")

            if pilihan == "1":
                film = "Nemo"
            elif pilihan == "2":
                film = "Kungfu Panda"
            else:
                film = "Pilihan tidak tersedia"

        case _:
            film = "Pilihan tidak tersedia"

if film == "Pilihan tidak tersedia":
    print("Maaf, pilihan tidak tersedia.")
else:
    print("Selamat Menyaksikan")