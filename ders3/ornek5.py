#girilen 2 sayının büyük ve küçük olanı ekrana yazdırın
# Büyük Sayı: 80
# Küçük Sayı: 20
#BAŞLA
#s1,s2 oku 
#EĞER s1>s2 ise "Büyük Sayı", s1 ,"Küçük Sayı: ",s2 yaz
#DEĞİLSE "Büyük Sayı", s2 ,"Küçük Sayı: ",s1 yaz
s1=int(input("1. Sayı: "))
s2=int(input("2. Sayı: "))
if s1>s2:
    print("Büyük Sayı: ",s1,"\nKüçük Sayı: ",s2)
else:
    print("Büyük Sayı: ",s2,"\nKüçük Sayı: ",s1)