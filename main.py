from math import ceil


def sayi_al(mesaj, alt=0, ust=100):
    while True:
        giris = input(mesaj).strip()
        if giris.isdecimal() and len(giris) <= 3:
            sayi = int(giris)
            if alt <= sayi <= ust:
                return sayi
        print(f"{alt} ile {ust} arasında bir tam sayı gir.")


def gerekli_final(vize, vize_yuzdesi, hedef, baraj):
    final_yuzdesi = 100 - vize_yuzdesi
    kalan = hedef * 100 - vize * vize_yuzdesi
    # Hedefin altında kalmamak için gereken notu yukarı yuvarla.
    gereken = ceil(kalan / final_yuzdesi)
    return max(gereken, baraj)


if __name__ == "__main__":
    print("Final Notu Hesaplayıcı")
    vize = sayi_al("Vize notun: ")
    agirlik = sayi_al("Vizenin ağırlığı (%) : ", 0, 99)
    print(f"Finalin ağırlığı: %{100 - agirlik}")
    hedef = sayi_al("Hedeflediğin ders ortalaması: ")
    baraj = sayi_al("Final barajı (yoksa 0): ")

    sonuc = gerekli_final(vize, agirlik, hedef, baraj)
    if sonuc > 100:
        print("Finalden 100 alsan bile bu hedefe ulaşamazsın.")
    else:
        print(f"Alman gereken en düşük final notu: {sonuc}")
