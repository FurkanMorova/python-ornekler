#girilen 3 sınav notunun ortalaması 50 den büyük ise GEÇTİ değilse 
#KALDI yazan python kodu
#Ortalamanız: 55.74
#GEÇTİ
s1=int(input("1. Sınav: "))
s2=int(input("2. Sınav: "))
s3=int(input("3. Sınav: "))
ort=(s1+s2+s3)/3
print("Ortalamanız: ",ort)
if ort>=50:
    print("GEÇTİ")
else:
    print("KALDI")