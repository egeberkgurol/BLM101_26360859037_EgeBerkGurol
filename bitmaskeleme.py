isimler = ["Guc", "Wifi", "Bluetooth", "Kamera",
           "Mikrofon", "Hoparlor", "Klavye", "Fare"]

sayi = 0

def goster(sayi):
    print("\nDonanim durumu:", format(sayi, "08b"))

    for i in range(8):
        if sayi & (1 << i):
            print(isimler[i], "Acik")
        else:
            print(isimler[i], "Kapali")


def ac(sayi, no):
    sayi = sayi | (1 << no)
    return sayi


def kapat(sayi, no):
    sayi = sayi & ~(1 << no)
    return sayi


def degistir(sayi, no):
    sayi = sayi ^ (1 << no)
    return sayi


while True:
    print("\n--- BIT MASKELEME ---")
    print("1- Durumlari goster")
    print("2- Ozellik ac")
    print("3- Ozellik kapat")
    print("4- Durumu degistir")
    print("5- Cikis")

    secim = input("Secim yap: ")

    if secim == "1":
        goster(sayi)

    elif secim == "2":
        print(isimler)
        no = int(input("Hangi ozellik acilsin (0-7): "))
        if no >= 0 and no <= 7:
            sayi = ac(sayi, no)
            goster(sayi)
        else:
            print("Yanlis numara")

    elif secim == "3":
        print(isimler)
        no = int(input("Hangi ozellik kapansin (0-7): "))
        if no >= 0 and no <= 7:
            sayi = kapat(sayi, no)
            goster(sayi)
        else:
            print("Yanlis numara")

    elif secim == "4":
        print(isimler)
        no = int(input("Hangi ozellik degissin (0-7): "))
        if no >= 0 and no <= 7:
            sayi = degistir(sayi, no)
            goster(sayi)
        else:
            print("Yanlis numara")

    elif secim == "5":
        print("Program bitti")
        break

    else:
        print("Yanlis secim")