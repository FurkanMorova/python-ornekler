#bir otoparkın ücret tarifesi aşağıdaki gibidir
# 0-1 saat ücretsiz 
#1-5 saat arası saat başı 70 TL
#5 saatten fazlası saat başı 60 TL
kalinan_sure=float(input("Kalınan Süre: "))
if kalinan_sure<=1:
    print("ÜCRETSİZ")
elif kalinan_sure>1 and kalinan_sure<=5:
    print("Ödenecek Ücret: ",(kalinan_sure*70))
else:
    print("Ödenecek Ücret: ",(kalinan_sure*60))