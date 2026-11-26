#üçgenler kenar uzunluklarına üçe ayrılır 
# EŞKENAR, İKİZKENAR ve ÇEŞİTKENAR
#kullanıcıdan 3 adet açı isteyin ve bu açılara göre
#üçgenin türünü ekrana yazdırın
aci1=int(input("1. AÇI: "))
aci2=int(input("2. AÇI: "))
aci3=int(input("3. AÇI: "))
if aci1==aci2 and aci1==aci3 and aci2==aci3:
    print("EŞKENAR")
elif aci1==aci2 or aci1==aci3 or aci2==aci3:
    print("İKİZKENAR")
elif aci1!=aci2 and aci1!=aci3 and aci2!=aci3:
    print("ÇEŞİTKENAR")
