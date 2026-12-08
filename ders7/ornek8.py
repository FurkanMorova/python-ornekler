#1 den kullanıcının girdiği sayıya kadar olan sayıların
#toplamı
toplam=0
sayi=int(input("Sayı Girin: "))
for i in range(1,sayi+1):
    toplam=toplam+i
    print(i)
print("----------------------")
print("Toplam: ",toplam)