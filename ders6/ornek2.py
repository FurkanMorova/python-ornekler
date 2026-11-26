#Bir firma işe alımlarda 40 yaş altı kişileri tercih etmektedir. 
#Bu şartı sağlayan kişilerde de sürücü belgesi olan üniversite 
#mezunlarını tercih etmektedir. Buna göre kullanıcıya önce yaşı 
# sorulsun. Yaşı 40 altı olmayanlara 
# “Üzgünüz, kriterlerimize uymuyorsunuz.” uyarısı verilerek 
# programdan çıkılırken; yaş şartı uyanlara diğer
#iki soruyu sorarak işe alınıp alınmadıklarını çıktı olarak 
# veren kodu yazınız.
yas=int(input("Yaşınız: "))
if yas>40:
    print("KRİTERLERİMİZE UYMUYORSUNUZ")
else:
    surucu=str(input("Sürücü Belgesi (e/h): "))
    mezuniyet=str(input("Mezuniyet Belgesi (e/h): "))
    if surucu=="e" and mezuniyet=="e":
        print("İŞE ALINDINIZ")
    else:
        print("İŞE ALINMADINIZ")