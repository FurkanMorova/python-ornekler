#girilen 10 adet sayıdan kaç tanesi negatif kaç tanesi 
#pozitif olduğunu bulan python kodu
p=0
n=0
for i in range(10):
    sayi=int(input("Sayı Girin: "))
    if sayi>=0:
        p+=1
    else:
        n+=1
    print("Pozitiflerin Adeti: ",p)
    print("Negatiflerin Adeti: ",n)