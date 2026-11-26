urun1=int(input("1. Ürün: "))
urun2=int(input("2. Ürün: "))
toplam=urun1+urun2
if toplam>1000:
    print("İndirimli Fiyat: ",(toplam*0.75))
else:
    print("Toplam Fiyat: ",toplam)