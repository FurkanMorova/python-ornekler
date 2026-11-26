#kullanıcıdan adını maaşını ve çalışma yılını isteyin.
# 0-5 yıl arası çalışanlara %10 
# 6-10 yıl arası çalışanlara %15
# 10 yıldan fazla çalışanlara %20 zam yapılacaktır
#ekrana Sayın ......... Zamlı Maaşınız: .........
ad=str(input("Adınız: "))
maas=float(input("Maaşınız: "))
yil=int(input("Çalışma Yılı: "))
if yil<=5:
    print(f"Sayın {ad}, Zamlı Maaşınız: {maas*1.1}")
elif yil>=6 and yil<=10:
    print(f"Sayın {ad}, Zamlı Maaşınız: {maas*1.15}")
elif yil>10:
    print(f"Sayın {ad}, Zamlı Maaşınız: {maas*1.20}")