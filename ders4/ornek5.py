#kullanıcıdan adını yaşını ve ofis programlarını bilip
#bilmediğini sorun eğer yaşı 40 tan küçük ofis prog.
# evet cevabını verirse ekrana
#Sayın ......., İşe Alındınız
#aksi takdirde
#Sayın ........, İşe Alınmadınız
ad=str(input("Adınız: "))
ofis=str(input("Ofis Prog. : "))
yas=int(input("Yaşınız: "))
if ofis=="evet" and yas<40:
    print(f"Sayın {ad}, İşe Alındınız")
else:
    print(f"Sayın {ad}, İşe Alınmadınız")