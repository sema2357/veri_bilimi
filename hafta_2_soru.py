# HAFTA 2 SORULAR
 
# İnsan Sınıfını Oluşturun:
# Bir Insan sınıfı tanımlayın.
# Bu sınıfın aşağıdaki özelliklere (attributes) sahip olmasını sağlayın:
# isim (string): İnsanın adı.
# yas (int): İnsanın yaşı.
# cinsiyet (string): İnsanın cinsiyeti.
# Yapıcı (constructor) metot kullanarak bu özellikleri sınıfa ekleyin.
# bilgi_ver() adlı bir metot tanımlayın, bu metot insanın ismini, yaşını ve cinsiyetini ekrana yazdırsın.

class İnsan:
    def __init__(self,isim,yas,cinsiyet):
        self.isim = isim
        self.__yas = yas
        self.cinsiyet = cinsiyet
    @property
    def yas(self):
        return self.__yas
    @yas.setter
    def yas(self,yeni_yas):
        self.__yas = yeni_yas
    def bilgi_ver(self):
        print(f"İnsanın ismi: {self.isim},\n Yaşı: {self.yas},\n Cinsiyeti: {self.cinsiyet}.")

# Hoca Sınıfını Oluşturun (Insan'dan Miras Alan):
# Hoca sınıfı, Insan sınıfından miras almalıdır.
# Bu sınıfın, ek olarak şu özelliği (attribute) olsun:
# brans (string): Hoca'nın branşı.
# konus() adlı bir metot oluşturun, bu metot şu cümleyi döndürmelidir:
# "{isim} adlı hoca {brans} dersini anlatıyor."

class Hoca(İnsan):
    def __init__(self,isim,yas,cinsiyet,brans):
        super().__init__(isim,yas,cinsiyet)
        self.brans = brans
    def konus(self):
        return f"{self.isim} adlı hoca {self.brans} dersini anlatıyor."

# Öğrenci Sınıfını Oluşturun (Insan'dan Miras Alan):
# Ogrenci sınıfı, Insan sınıfından miras almalıdır.
# Bu sınıfın, ek olarak şu özellikleri (attributes) olsun:
# sinif (string): Öğrencinin sınıfı.
# okul_no (int): Öğrencinin okul numarası.
# katil() adlı bir metot oluşturun, bu metot şu cümleyi döndürmelidir:
# "{isim} adlı öğrenci {sinif} sınıfında derse katılıyor."

class ogr(İnsan):
    def __init__(self,isim,yas,cinsiyet,sinif,okul_no):
        super().__init__(isim,yas,cinsiyet)
        self.sinif = sinif
        self.__okul_no = okul_no
    @property
    def okul_no(self):
        return self.__okul_no
    @okul_no.setter
    def okul_no(self,yeni_okul_no):
        self.__okul_no = yeni_okul_no
    def katil(self):
        return f"{self.isim} adlı öğrenci {self.sinif} sınıfında derse katılıyor."
    def konus(self):
        return f"{self.isim} adlı öğrenci dersi dinliyor."

# Insan, Hoca ve Ogrenci sınıflarından nesneler oluşturun.
# Her sınıf için en az bir nesne oluşturun ve bu nesneler üzerinden şu işlemleri yapın:
# bilgi_ver() metodunu çağırarak her nesnenin bilgilerini ekrana yazdırın.
# konus() ve katil() metodunu ilgili sınıflar için çağırın.

i_1 = İnsan("Ali",23,"erkek")
h_1 = Hoca("veli",40,"erkek","fizik")
o_1 = ogr("sema",22,"kadın",3,"veri bilimi")

i_1.bilgi_ver()
h_1.bilgi_ver()
o_1.bilgi_ver()
print(h_1.konus())
print(o_1.katil())

# Kapsülleme (Encapsulation) Kullanın:
# yas ve okul_no özelliklerini gizleyin (private hale getirin).
# yas ve okul_no değerlerini güncellemek ve okumak için get_yas() ve set_yas(), get_okul_no() ve set_okul_no() gibi getter ve setter metotları oluşturun.

o_1.okul_no = 9999
print(o_1.okul_no)

o_1.yas = 1000
print(o_1.yas)

# Çok Biçimlilik (Polymorphism) Uygulayın:
# konus() metodu hem Hoca hem de Ogrenci sınıflarında farklı şekillerde davranmalıdır. Aynı isimdeki metodun farklı işlevler gösterebilmesi polimorfizmi sağlayacaktır.

print(h_1.konus())
print(o_1.konus())

"""
class sema:
    def __init__(self,yas):
        self.__yas = yas
s = sema(23)
print(s._sema__yas)"""