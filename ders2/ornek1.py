#input() Fonksiyonu: 
#kullanıcıdan veri alacağımız durumlar input 
#fonksiyonunu kullanırız

#NOT: kullanıcın girdiği veriler string olarak hafızada tutulur
#eğer matematiksel bir işlem yapacaksanız sayısal veri tiplerine(int,float)
#dönüştürmeniz şarttır

#str(metinsel) bir ifade isteyeceğimiz durumlarda
ad=str(input("Adınız: "))
soyad=input("Soyadınız: ")

#int(tam sayı) ile veri girişi yapılacak durumlar
yas=int(input("Yaşınız: ")) # "24" int("24") -> 24

#float(ondalıklı) bir değer istenilecek durumlarda
boy=float(input("Boyunuz: "))