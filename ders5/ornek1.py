# Spor salonuna kayıt olmak isteyen kullanıcıya fiyat bilgisi vermek isteyen bir sistem
# tasarlayın gelen kişi 
# 1-6 ay arasında kayıt olmak isterse aylık 2500 TL
# 7-12 ay arasında kayıt olmak isterse aylık 2250 TL
# 12 aydan daha fazla süre kayıt olmak isterse aylık 2000 TL ücret ödemesi gerekmektedir
#Buna göre kullanıcıdan adını ve kaç ay kayıt olmak istediğini sorun buna göre
# ödemesi gereken toplam tutarı hesaplayın

ad=str(input("Adınız: "))
ay=int(input("Kayıt Olunacak Ay: "))
if ay<=6:
    print(f"Ödenecek Tutar: {ay*2500} TL")
elif ay>=7 and ay<=12:
    print(f"Ödenecek Tutar: {ay*2250} TL")
elif ay>=13:
    print(f"Ödenecek Tutar: {ay*2000} TL")