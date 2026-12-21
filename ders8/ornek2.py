#kullanıcıdan kaç farklı ürün alacağını sorun.
#her ürün için kaç adet alacağını sorup toplam ücreti hesaplayın
#Ürünler: 
# Ayakkabı 2000 TL 
# Kazak 1000 TL
# Mont 1500 TL
# Pantolon 1200 TL

kac_farkli=int(input("Kaç Farklı Alacaksınız: "))
ucret=0
for i in range(kac_farkli):
    urunad=str(input("Ürün Adı: ")).lower()
    urunadet=int(input("Ürün Adeti: "))
    if urunad=="ayakkabı":
        ucret+=(urunadet*2000)
        print(f"{urunad} x{urunadet} = {urunadet*2000} TL")
    elif urunad=="kazak":
        ucret+=(urunadet*1000)
        print(f"{urunad} x{urunadet} = {urunadet*1000} TL")
    elif urunad=="mont":
        ucret+=(urunadet*1500)
        print(f"{urunad} x{urunadet} = {urunadet*1500} TL")
    elif urunad=="pantolon":
        ucret+=(urunadet*1200)
        print(f"{urunad} x{urunadet} = {urunadet*1200} TL")
    else:
        print("Ürün Yok")
print("---------------------")
print("Toplam Ücret: ",ucret," TL")