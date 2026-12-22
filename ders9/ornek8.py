#kullanıcının gireceği sayıya kadar rastgele sayı üreten ve sonucunda
#kaçının çift kaçının tek olduğunu ve üretlien sayı adetini ekrana yazdıran
#python kodu
import random
cift=0
tek=0
kullanici=int(input("Sayı: "))
sayi=0
while(sayi!=kullanici):
    sayi=random.randint(1,100)
    if sayi%2==0:
        cift+=1
    else:
        tek+=1
print("Çiftlerin Adeti: ",cift)
print("Teklerin Adeti: ",tek)
print("Üretilen Sayı Adeti: ",(tek+cift))
