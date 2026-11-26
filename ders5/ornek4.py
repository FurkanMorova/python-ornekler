#kullanıcı tarafından girilen hava sıcaklığı 
#5 derece ve altındaysa SOĞUK
#6-14 derece arasındaysa ILIK
#15 ve daha fazlaysa SICAK  çıktılarını veren kodu yazın
hava=float(input("Hava Sıcaklığı: "))
if hava<=5:
    print("SOĞUK")
elif hava>=6 and hava<=14:
    print("ILIK")
else:
    print("SICAK")