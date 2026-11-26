#yaşam süresinin artmasından sonra yaş grupları şu şekilde değerlendirilmeye
#başlanmıştır
# 0-17 arası ÇOCUK
# 18-30 arası GENÇ
# 31-60 arası ORTA YAŞLI
# 60 dan büyükllerse YAŞLI olarak kategorilendirilebilir
#kullanıcı doğum yılını girecek siz bu doğum yılından yaşını hesaplayıp
#hangi kategoride olduğunu ekrana yazdırın
dogum_yili=int(input("Doğum Yılınız: "))
yas=2026-dogum_yili
print("YAŞINIZ: ",yas)
if yas<=17:
    print("ÇOCUK")
elif yas>=18 and yas<=30:
    print("GENÇ")
elif yas>=31 and yas<=60:
    print("ORTA YAŞLI")
elif yas>=61:
    print("YAŞLI")