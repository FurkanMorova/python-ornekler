#1-20 arasında rastgele bir sayı üretin ve kullanıcının
#bu sayıyı maks. 5 kerede bulmasını sağlayın
import random
pc=random.randint(1,20)
for i in range(5):
    tahmin=int(input("Tahmin: "))
    if tahmin==pc:
        print("DOĞRU BİLDİNİZ")
        break #döngüyü sonlandırır
    else:
        print("TEKRAR DENEYİN")
        print(pc)
