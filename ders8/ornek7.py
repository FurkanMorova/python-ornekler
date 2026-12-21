#rastgele üretilen 10 adet sayıdan kaç tanesinin çift 
#kaç tanesinin tek olduğunu bulan python kodu
import random
cift=0
tek=0
for i in range(10):
    x=random.randint(1,100)
    print(x)
    if x%2==0:
        cift+=1
    else:
        tek+=1
print("Tek Adet: ",tek)
print("Çift Adet: ",cift)