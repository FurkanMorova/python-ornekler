#while döngüsü ile kullanıcının girdiği sayının faktöriyelini hesaplayan
#python kodu -> 1 den kullanıcının girdiği sayıya kadar olan sayıların
#çarpımı   5 = 1*2*3*4*5

sayi=int(input("Sayı Girin: "))
i=1
faktoriyel=1
while(i<=sayi): #i değişkeni kullanıcının girdiği küçük veya eşitse döngüye gir
    print(i)
    faktoriyel*=i 
    i+=1
print(f"{sayi}! = {faktoriyel}")