bagaj=int(input("Bagaj Ağırlığınız: "))
if bagaj<=20:
    print("Ek Ücret Ödemenize Gerek Yok")
else:
    ekucret=(bagaj-20)*100
    print("Ödenecek Ek Tutar: ",ekucret," TL")