#girilen 3 sayıdan en büyüğünü ekrana yazdıran python kodu
s1=int(input("1. Sayı: "))
s2=int(input("2. Sayı: "))
s3=int(input("3. Sayı: "))
if s1>s2 and s1>s3:
    print("En Büyük Sayı: ",s1)
elif s2>s1 and s2>s3:
    print("En Büyük Sayı: ",s2)
else:
    print("En Büyük Sayı: ",s3)