#kullanıcının gireceği sayı adeti kadar rastgele sayı
#üretilecek bu sayıların toplamı ve ortalamasını ekrana
#yazdıran python kodu
import random
toplam=0
adet=int(input("Üretilecek Sayı Adeti: "))
for i in range(adet):
    x=random.randint(1,100)
    toplam+=x
    print(x)
print("Toplam: ",toplam)
print("Ortalama: ",(toplam/adet))