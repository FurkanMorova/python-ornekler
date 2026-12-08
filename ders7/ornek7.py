#kullanıcının girdiği iki sayı arasındaki sayıları ekrana yazdırın   
#kullanıcının girdiği 1. sayı büyükse 
#büyük sayıdan küçük sayıya doğru sıralayacak
#2. sayı büyükse küçük sayıdan büyük sayıya doğru
bas=int(input("Başlangıç: "))
bit=int(input("Bitiş: "))
if bas<bit:
    for i in range(bas,bit+1):
        print(i)
elif bas==bit:
    print("İKİ SAYI EŞİT")
else:
    for i in range(bas,bit-1,-1):
        print(i)