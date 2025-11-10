def uchta_sonni_ortachasi(son1:int,son2:int,son3:int)->float:
    avarage=(son1+son2+son3)/3
    return avarage

print(uchta_sonni_ortachasi(15,14,16))

#2
def eng_katta(*args):
    return max(args)

print(eng_katta(3, 5, 7, 2))
#3
def sozlarni_birlashtir(*args):
    return " ".join(args)

print(sozlarni_birlashtir("Salom", "dunyo", "!"))

#4
def ortacha(*args):
    return sum(args) / len(args)

print(ortacha(4, 6, 10))    

#5
def xodim_malumotlari(**kwargs):
    for kalit, qiymat in kwargs.items():
        print(f"{kalit.capitalize()}: {qiymat}")

xodim_malumotlari(ism="Islombek", yosh=13, lavozim="Dasturchi")  

#6
def talaba_malumotlari(**kwargs):
    return ", ".join(f"{k}: {v}" for k, v in kwargs.items())

print(talaba_malumotlari(ism="Islombek", yosh=13, yonalish="It"))

#7
def amallar(*args, **kwargs):
    amal = kwargs.get("amal", "yigindi")
    if amal == "yigindi":
        return sum(args)
    elif amal == "kopaytma":
        natija = 1
        for i in args:
            natija *= i
        return natija
    else:
        return "Notogri  amal"
        

print(amallar(2, 3, 4, amal="kopaytma")) 
print(amallar(1, 2, 3, 4))         

#8
def foydalanuvchi(**kwargs):
    return kwargs

print(foydalanuvchi(ism="Malika", yosh=25, manzil="Toshkent"))

#9
def umumiy_tolov(*args, **kwargs):
    chegirma = kwargs.get("chegirma", 0)
    jami = sum(args)
    chegirmali = jami - (jami * chegirma / 100)
    return chegirmali

print(umumiy_tolov(10000, 25000, 5000, chegirma=10))

#10
def salomlash(*args, **kwargs):
    salom = kwargs.get("salom", "Salom")
    for ism in args:
        print(f"{salom}, {ism}!")

salomlash("Islombek", "Azizbek", "Otabek", salom="Hello")