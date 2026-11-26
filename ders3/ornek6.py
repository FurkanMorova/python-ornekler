#üçgenin iç açıları toplamı 180dir kullanıcıdan alacağınız 
#3 açıya göre Bu bir üçgendir veya bu bir üçgen değildir
#çıktısını veren kodu yazınız.
aci1=int(input("1. AÇI: "))
aci2=int(input("2. AÇI: "))
aci3=int(input("3. AÇI: "))
toplam=aci1+aci2+aci3
if toplam==180:
    print("BU BİR ÜÇGENDİR")
else: 
    print("BU BİR ÜÇGEN DEĞİLDİR")