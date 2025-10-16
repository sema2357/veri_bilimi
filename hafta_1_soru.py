# HAFTA 1 SORULAR

#Bir Dikdortgen sınıfı oluşturun. Bu sınıfın genişlik ve yükseklik bilgilerini alın ve bir metot aracılığıyla alanı hesaplayıp döndürün.
"""
class Dikdortgen:
    def __init__(self,en,boy):
        self.en = en
        self.boy = boy
    
    def alan_hesapla(self):
        return self.en*self.boy

d = Dikdortgen(20,30)
print(d.alan_hesapla())"""

#Bir Kare sınıfı oluşturun. Bu sınıfın bir kenar uzunluğu olsun ve kenarı verilen kareyi ekrana yazdıran bir metot yazın (metot sadece yazdırma yapacak, değer döndürmeyecek).
"""
class Kare:
    def __init__(self,kenar):
       self.kenar = kenar

    def kare_yazdir(self):
       for i in range(self.kenar):
          print("*"*self.kenar)
k = Kare(5)
k.kare_yazdir()"""

# Bir HesapMakinesi sınıfı oluşturun ve iki veya üç sayı arasında toplama yapabilen bir metot yazın. Üçüncü sayı verilmezse, iki sayıyı toplasın.
"""
class HesapMakinesi:
    def toplama(self,x,y,z = 0):
        return x + y + z

h = HesapMakinesi()
print(h.toplama(2,3,9))
"""

# Bir Merhaba sınıfı oluşturun ve kullanıcıdan herhangi bir bilgi almadan "Merhaba Dünya" yazdıran bir metot oluşturun. Bu metot, herhangi bir değer almaz ve döndürmez.
"""
class Merhaba:
    def yazdir(self):
        print("Merhaba Dünya")
s = Merhaba()
s.yazdir()"""

# İnsan Sınıfı:
# İnsan sınıfında bir yapıcı (constructor) metot bulunur. Bu metot kişinin adı ve yaşı gibi özellikleri alır.
# Ayrıca, konus adında bir metot tanımlarız; bu metot genel bir konuşma yapar.
#   Hoca Sınıfı:
# Hoca sınıfı, İnsan sınıfından miras alır.
# konus metodunu ezerek farklı bir konuşma yapar.
# ders_ver adında bir metodumuz olacak. Bu metot, hocanın ders verdiğini belirten bir mesaj yazdırır.
# Her hocanın kendine ait benzersiz bir sicil numarası olur. Bu, yapıcı metodunda verilir.
"""
class İnsan:
    def __init__(self,ad,yas):
        self.ad = ad
        self.yas = yas
    
    def konus(self):
        print("Herkese Merhaba İnsan Sınıfının İçindesiniz.")
class Hoca(İnsan):
    def __init__(self,ad,yas,sicil_no):
        super().__init__(ad,yas)
        self.sicil_no = sicil_no
    def konus(self):
        print("herkese merhaba HOCA sınıfı içindesiniz.")
    def  ders_ver(self):
        print("Hoca ders verdi!")
h = Hoca("ali",55,123)
h.konus()"""


        

