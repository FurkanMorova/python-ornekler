#kullanıcıdan harcadığı elektrik miktarını sorun. kwh
#ilk 100kwh birim fiyat 2TL
#100kwh üzerindeki harcamalar için birim fiyat 3.5TL
#toplam faturayı hesaplayın
# negatif tüketim girildiğinde "GEÇERSİZ TÜKETİM" 
kwh=int(input("Harcanılan Elektrik: "))
if kwh<100 and kwh>=0:
    print(f"Fatura Tutarı: {kwh*2} TL")
elif kwh>=100:
    print(f"Fatura Tutarı: {kwh*3.5} TL")
else:
    print("GEÇERSİZ TÜKETİM")
    
