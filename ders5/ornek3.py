#Kullanıcının girdiği boy ve ağırlık değerlerine göre vücut kitle indeksini 
# (VKİ=ağırlık/(boy*boy), 
# boy metre cinsinden verilmeli) hesaplayınız. 
#VKİ 18 ile < 25 aralığındaysa normal,
#VKİ 25 ile <30 aralığındaysa kilolu,
#VKİ 30 ve daha yüksekse obez,
#VKİ 35 ve daha fazlaysa ciddi obez olarak kabul edilir.
#VKİ’ni hesaplayarak kişinin durumunu yazdırınız
boy=float(input("Boyunuz: "))
kilo=float(input("Kilonuz: "))
vki=(kilo/(boy*boy))
print("VKİ : ",vki)
if vki>=18 and vki<=25:
    print("NORMAL")
elif vki>25 and vki<30:
    print("KİLOLU")
elif vki>=30 and vki<35:
    print("OBEZ")
elif vki>=35:
    print("CİDDİ OBEZ")