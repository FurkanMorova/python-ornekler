#kullanıcıdan vize ve final notunu alın.
#ortalamasını hesaplarken 
#vize notunun 40%ı + final notunun 60%ı
#hesaplanarak bulunur 
vize=int(input("Vize Notu: "))
final=int(input("Final Notu: "))
ortalama=(vize*0.40)+(final*0.60)
print("Ortalamanız: ",ortalama)