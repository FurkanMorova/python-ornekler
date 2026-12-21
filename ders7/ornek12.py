#kullanıcıya kaç adet sipariş vereceğini sorun
#ve bu sipariş adeti kadar kullanıcıya kahve türünü
#sorun LATTE -> 100 FİLTRE ->50 AMERICANO ->75 
#ve sonunda toplam ücreti ekrana yazdıran python kodu 
siparis_adet=int(input("Sipariş Adeti: "))
ucret=0
for i in range(siparis_adet):
    kahve=str(input("Kahve Türü: ")).upper() #latte -> LATTE , Latte -> LATTE
    if kahve=="LATTE":
        ucret+=100
    elif kahve=="FİLTRE":
        ucret+=50
    elif kahve=="AMERICANO":
        ucret+=75
    else:
        print("MENÜDE BÖYLE BİR ÜRÜN BULUNMUYOR")
print("ÖDENECEK ÜCRET: ",ucret," TL")