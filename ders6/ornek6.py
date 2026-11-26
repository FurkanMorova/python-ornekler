#Sinema bileti hesaplama 🎬
#Bir müşterinin sinema bileti için fiyatlandırma:
#Öğrenci bileti: 100 TL
#Tam bilet: 150 TL
#VIP bilet: 250 TL
#Ekstra seçenekler:
#3D film seçilirse: +30 TL
#Mısır alınırsa: +50 TL
#İçecek alınırsa: +25 TL
#Görev: Kullanıcıdan bilet türünü ve ekstra seçenekleri alarak toplam ücreti hesapla.
ucret=0
bilet=str(input("sinema biletinizin türü"))
if bilet==("öğrenci"):
    ucret+=100
elif bilet==("tam"):
    ucret+=150
elif bilet==("vip"):
    ucret+=250
ekstra=str(input("3d ister misiniz"))
if ekstra==("e"):
    ucret+=30
ekstra2=str(input("mısır ister misiniz"))
if ekstra2==("e"):
    ucret+=50
ekstra3=str(input("içecek ister misiniz"))
if ekstra3==("e"):
    ucret+=25
print(ucret)
