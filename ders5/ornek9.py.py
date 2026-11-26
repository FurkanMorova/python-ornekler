#kullanıcıdan sınav notunu girmesini isteyin
#0-49 arasındaysa Başarısız
#50-69 arasındaysa Orta
#70-84 iyi
#85-100 çok iyi
snot=int(input("NOT: "))
if snot>0 and snot<=49:
    print("BAŞARISIZ")
elif snot>=50 and snot<=69:
    print("ORTA")
elif snot>=70 and snot<=84:
    print("İYİ")
elif snot>=85 and snot<=100:
    print("ÇOK İYİ")
else:
    print("HATALI NOT")
