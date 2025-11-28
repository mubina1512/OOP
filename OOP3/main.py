#1
class Car:
    def __init__(self,model,year):
        self.model=model
        self.year=year

m=Car("Cobalt",2019)
print(m.model)
print(m.year)

#2
class Student:
    def __init__(self,ism,yosh):
        self.ism=ism
        self.yosh=yosh

s=Student("Kumush",13)
print(s.ism)
print(s.yosh)

#3
class Rectangle:
    def __init__(self,uzunlik,kenglik):
        self.uzunlik=uzunlik
        self.kenglik=kenglik
    
    def Maydon(self):
        return self.uzunlik*self.kenglik
        
k=Rectangle(4,5)
print(k.Maydon())

#4
class Phone:
    def __init__(self,model,xotira):
        self.model=model
        self.xotira=xotira

    def Konstruktor(self):
        return f"Telefon yaratildi. Uning modeli: {self.model}, xotirasi esa: {self.xotira}"

d=Phone("iPhone 13",256)
print(d.Konstruktor())

#5
class BankAccount:
    def __init__(self,balans):
        self.balans=balans

    def construktor(self):
        return f"Hisob ochildi. Balansi {self.balans}"

b=BankAccount(1500000)
print(b.construktor())

#6
class Store:
    tax=12
    def __init__(self,name,soni):
        self.name=name
        self.soni=soni

    def __str__(self):
        return f"Mahsulot nomi {self.name}. Mahsulot soni esa {self.soni}"

b=Store("Xudi",20)
print(b.name)
print(b.soni)

#7
class School:
    country="Uzbekistan"
    def __init__(self,nomi,oquvchilar_soni):
        self.nomi=nomi
        self.soni=oquvchilar_soni

    def tanishtiruv(self):
        return f"Bizning maktabimiz {self.nomi} maktab, oquvchilarimiz soni esa {self.soni}ta. Bizning maktabimiz {self.country}da"

c=School(153,2000)
print(c.tanishtiruv())

#8
class Worker:
    company="Google"
    def __init__(self,ism,lavozim):
        self.ism=ism
        self.lavozim=lavozim

    def Kumush(self):
        return f"{self.ism}ning ishlaydigan kompaniyasi {self.company} lavozimi esa {self.lavozim}"

d=Worker("Kumush","Junior")
print(d.Kumush())

#9

#10
class University:
    max_students=1000
    def __init__(self,ismi,yonalishi):
        self.ismi=ismi
        self.yonalishi=yonalishi

    def talaba(self):
        return f"Talabaning ismi {self.ismi}. Talabaning yonalishi {self.yonalishi}. Bizning max oquvchilarimiz soni {self.max_students}"