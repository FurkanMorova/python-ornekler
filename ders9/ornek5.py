#klavyeden 0 girilinceye kadar girilen tüm sayıları toplayan python kodu
sayi=1
toplam=0
while(sayi!=0): #sayı 0 değilse döngüye girer 0 sa döngü biter
    sayi=int(input("Sayı Girin: "))
    toplam+=sayi

print("Toplam: ",toplam)

#Sonsuz Döngü ile Yapımı
toplam=0
while True: #sonsuz döngü oluşturur
    sayi=int(input("Sayı Girin: "))
    toplam+=sayi
    if(sayi==0):
        print("Toplam: ",toplam)
        break 
        
