#Kullanıcıdan boyunu santimetre (cm) cinsinden girmesi istenir.
#Eğer kullanıcının boyu 120 cm veya daha fazla ise,
    #Kullanıcıdan yaşını girmesi istenir.
    #Eğer yaşı 12’den küçükse, bilet ücreti 150 TL olarak belirlenir.
    #Eğer yaşı 12 ile 18 arasındaysa, bilet ücreti 250 TL olarak belirlenir.
    #Eğer yaşı 18’den büyükse, bilet ücreti 350 TL olarak belirlenir.
#Eğer kullanıcının boyu 120 cm’den küçükse,
#Kullanıcıya hız trenine binme koşulunu sağlamadığı belirtilir ve program sonlanır.
boy=int(input("Boyunuz: "))
if boy>=120:
    yas=int(input("Yaşınız: "))
    if yas<12:
        print("Bilet Ücreti: 150 TL")
    elif yas>=12 and yas<18:
        print("Bilet Ücreti: 250 TL")
    elif yas>=18:
        print("Bilet Ücreti: 350 TL")
else:
    print("TRENE BİNME KOŞULLARINI SAĞLAMIYORSUNUZ")