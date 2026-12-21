#kullanıcının gireceği kadar gireceği sayı 
# aralığında rastgele sayılar üretilen python kodu
import random
adet=int(input("Kaç Adet Sayı Üretmek İstersiniz: "))
minimum=int(input("En Az: "))
maksimum=int(input("En Yüksek: "))
for i in range(adet):
    print(random.randint(minimum,maksimum))