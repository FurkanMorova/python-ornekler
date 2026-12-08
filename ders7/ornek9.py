#kullanıcının gireceği 10 adet sayının toplamı 
#ve ortalaması
toplam=0
for i in range(10):
    sayi=int(input("Sayı Girin: "))
    toplam=toplam+sayi   #toplam+=sayi
print("Toplam: ",toplam)
print("Ortalama: ",(toplam/10))