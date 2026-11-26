#kullanıcıya sinema yada tiyatro tercihi sorulsun
#Sinema izlemek için 400 TL,
#Tiyatro için 300 TL
# öğrencilere %50 indirim yapıldığını düşünülerek
# öğrenci indirimli fiyat değilse normal fiyat üzerinden
# toplam tutarı hesaplayın
ucret=0
tercih=str(input("Sinema veya Tiyatro: "))
if tercih=="sinema":
    ucret+=400
elif tercih=="tiyatro":
    ucret+=300
else:
    print("HATALI SEÇİM")

ogrenci_mi=str(input("Öğrenci mi: "))
if ogrenci_mi=="evet":
    ucret=ucret/2

print("ÖDENECEK TUTAR: ",ucret)
