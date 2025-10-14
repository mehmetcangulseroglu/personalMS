#personel management system
class Personel():
    
    toplam_personel=0
    zam_orani=1.20

    def __init__(self,ad,departman,maas):
        self.ad=ad
        self.departman=departman
        self.maas=maas
        Personel.toplam_personel+=1

    def bilgiler(self):#mesela bu metodu çağırmak istesen nesne oluşturman gerekir
        return f"Ad: {self.ad} ,Departman: {self.departman} Maas: {self.maas}"  
    

    #sınıfa ait metoddur cls parametre olarak alır ve nesne oluşturmadan çağırabilirsin bu metodları
    @classmethod 
    def toplamPersonelSayisi(cls):
        return f"Şirketimizdeki toplam personel sayısı: {cls.toplam_personel}"
    

    @classmethod
    def string_ile_olustur(cls,bilgiStr):
        ad,departman,maas=bilgiStr.split(",")
        return cls(ad,departman,int(maas))
    
    @classmethod
    def toplu_zam(cls,yeni_oran):
        cls.zam_orani=yeni_oran


def menu():
 while True:
    print("\nPersonel Yönetim Sistemine Hoşgeldiniz")
    print("1-Personel Ekle")
    print("2-Toplam Personel Sayısı")
    print("3-Tüm Personel Listesi")
    print("4-Zam oranını görüntüle")
    print("5-Çıkış")
   

    personelListesi=[]

    
    secim=input("Lütfen 1-5 arasında bir tuşlama yapınız: ")
    if secim=="1":
        ad=input("Personel Adı: ")
        departman=input("Departman: ")  
        maas=int(input("Maaş: "))
        p=Personel(ad,departman,maas)
        personelListesi.append(p)
        print(f"{p.ad} adlı personel eklendi.")
        
    elif secim=="2":
        print(Personel.toplamPersonelSayisi())
        
    elif secim=="3":
        for personel in personelListesi:
            print(personel.bilgiler())
        
    elif secim=="4":
        print(f"Zam oranı: {Personel.zam_orani}")
    elif secim=="5":
        print("Çıkış yapılıyor...")
        break
        
    else:
        print("Hatalı tuşlama yaptınız. Tekrar deneyiniz.")
        continue


menu()

"""

p1 = Personel("Ali","İK",50000)
print(p1.bilgiler())
p2= Personel("Veli","Muhasebe",60000)
print(p2.bilgiler())
print(Personel.toplamPersonelSayisi())

Personel.toplu_zam(1.30)
print(Personel.zam_orani)
print(f"alinin zamlı maaşı: {p1.maas*Personel.zam_orani}")
"""