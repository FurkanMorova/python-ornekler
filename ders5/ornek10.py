#Kullanıcının hesabında 5000 TL bulunmaktadır. Kullanıcıdan çekmek istediği tutarı alınız.
#Çekilecek tutar bakiyeden büyükse "Yetersiz bakiye."
#Çekilecek tutar bakiyeden küçük veya eşitse kalan bakiyeyi hesaplayınız.
#Çekilecek tutar 0 veya daha küçükse "Geçersiz tutar." uyarısı veriniz.
bakiye=5000
tutar=int(input("Çekilecek Tutar: "))
if tutar>bakiye:
    print("YETERSİZ BAKİYE")
elif tutar<=bakiye:
    print(f"Kalan Bakiye: {bakiye-tutar} TL")
if tutar<=0:
    print("GEÇERSİZ TUTAR")