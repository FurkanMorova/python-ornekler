#Müşterinin pizza siparişi için aşağıdaki boyutlara göre ücretlendirilecektir:
#Küçük boy (S) pizza: 250 TL
#Orta boy (M) pizza: 300 TL
#Büyük boy (L) pizza: 350 TL
#Eğer  müşteri pizzasında extra peynir isterse pizza boyutlarına göre aşağıdaki fiyatlar 
# eklenecektir:
#Küçük boy (S) pizzaya +20 TL
#Büyük boy (L) ve orta boy (M) pizzaya +30 TL
#Kullanıcı yanına bir de içecek alacaksa
#Pizza boyutu fark etmeksizin +20 TL

ucret=0
#BOYUT İŞLEMLERİ
boyut=str(input("Pizza Boyutu: "))
if boyut=="s":
    ucret+=250
elif boyut=="m":
    ucret+=300
elif boyut=="l":
    ucret+=350
else:
    print("hatalı seçim")

#EXTRA PEYNİR İŞLEMLERİ
extra=str(input("Extra Peynir: "))
if extra=="e":
    if boyut=="s":
        ucret+=20
    elif boyut=="m" or boyut=="l":
        ucret+=30

#İÇECEK İŞLEMLERİ
icecek=str(input("İçecek: "))
if icecek=="e":
    ucret+=20

print(f"Toplam Ödenecek Tutar: {ucret} TL")

