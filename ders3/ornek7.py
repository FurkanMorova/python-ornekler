#girilen 2 ürünün toplam fiyatı 1000 tlden yüksek ise 
#20 indirim değilse indirimsiz fiyatı hesaplayan ekran çıktısı olarak ÖRNEK
#Eğer indirimliyse 
#       Toplam Tutar: 2000
#       İndirimli Tutar: 1600 
#Eğer indirim yoksa
#       Toplam Tutar: 300
urun1=float(input("Ürün 1: "))
urun2=float(input("Ürün 2: "))
toplam=urun1+urun2
if toplam>=1000:
    print("Toplam Tutar: ",toplam)
    print("İndirimli Tutar: ",(toplam*0.80))
else:
    print("Toplam Tutar: ",toplam)
    
