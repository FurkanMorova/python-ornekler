#klavyeden 0 girilinceye kadar girilen tüm sayıları toplayan
#ve girilen sayı adetini ekrana yazdıran python kodu
sayi=1
toplam=0
adet=0
while(sayi!=0): #sayı 0 değilse döngüye girer 0 sa döngü biter
    sayi=int(input("Sayı Girin: "))
    adet+=1
    toplam+=sayi

print("Toplam: ",toplam)
print("Girilen Sayıların Adeti: ",adet)

