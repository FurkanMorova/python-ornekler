# 0-100 arasında rastgele sayılar üretin 0 a denk geldiğinde kaç adet sayı üretildiğini
#sayıların toplamını ortalamasını ekrana yazdırın
import random
toplam=0
adet=0
sayi=1
while(sayi!=0):  #sayi 0a eşit değilse döngüye girer
    sayi=random.randint(0,100)
    adet+=1
    toplam+=sayi
    print(sayi)
print("Toplam: ",toplam)
print("Üretilen Sayı Adeti: ",adet)
print("Ortalama: ",(toplam/adet))