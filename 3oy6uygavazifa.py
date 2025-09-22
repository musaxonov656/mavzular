
#                  TERIMINAL CODLAR DARSDA TUSHUNTIRILGAN    PowerShell uchun

#  ls    "papka ichdagi fayl va papkalarni ko'rsatadi"
#  pwd   "hozir qaysi joyda turganimizni ko'rsatadi"
#  cd    "boshqa papkaga o'tish" misol uchun "cd C:\Windows" C:\Windowspapkaga o'tadi
#  in    "fayl yaratadi" in ali.txt "ali.txt"nomli bosh fayl yaraladi    keyinesa {ls} qilsa osha yaralgan fayl chiqadi
#  cat   "fayl ichidagi matinni ko'rish" {cat ali.txt} teriladi agarda fayl bo'sh bo'lsa hech narsa chiqmaydi
#  cp    "fayl nusxasini olish" {cp ali.txt vali.txt} ali.txt faylidan vali.txt degan nusxa yaratadi
#  mv    "fayl nomini o'zgartirish/ko'chirish" {mv ali.txt umid.txt} terilsa umid.txtga o'zgartiradi
#  rm    "fayl yoki papkani o'chirish" {rm ali.txt} faylni o'chiradi
#  new-item    "symbolic link yaratish" {}
#  clear   "terminal oynasini tozalash" {clear} buyrug'i berilganida terminalda yozilgan barcha malumotlar but kul ochib ketaadi



#               TERIMINAL CODLAR ALOHIDA 10 TA            PowerShell  uchun
# Get-Help:           buyruq haqida qo‘llanma ko‘rsatadi.
# echo:               matnni konsolga chiqarish yoki faylga yozish.
# Get-Content         fayl.txt -TotalCount 10:          faylning oxirgi (tail) qatorlarini chiqaradi.
# Select-String       "matn" fayl.txt: vfayl ichidan qidirish qiladi.
# Get-ChildItem       Recurse -Filter: fayl yoki papkani qidirish.
# Get-History:        terminalda avval bajarilgan buyruqlar ro‘yxatini ko‘rsatadi.
# whoami:             joriy foydalanuvchi nomini ko‘rsatadi.





# mutable bu o'zgaruvchan yani obyekt yaratilgandan keyin uni  o'zgartirish mumkin
# misol uchun: list, dict, set  yani ichidagi qiymatni o'chirish qo'shish o'zgartirish mumkin

# Immutable (o‘zgarmas)
# Manosi: obyekt yaratilgandan keyin uni o‘zgartirish mumkin emas.
# Misol: int, float, str, tuple
# Agar o‘zgartirmoqchi bo‘lsak, asl obyekt o‘zgarmaydi, balki yangi obyekt yaratiladi

#               Mutable – qiymatini joyida o‘zgartirish mumkin.
#               Immutable – o‘zgartirish mumkin emas, faqat yangi obyekt yaratiladi.



# collections moduli
# Python’da standart kutubxona bo‘lib, maxsus ma’lumot tuzilmalarini taqdim etadi.
# Oddiy list, dict, tuple va set dan tashqari, tezroq va qulayroq ishlash uchun mo‘ljallangan obyektlarni beradi.
# Asosiy obyektlari:
# namedtuple – tuple ga o‘xshash, lekin elementlarga nom orqali murojaat qilish mumkin.
# deque – chap va o‘ng tomonidan tezkor qo‘shish/o‘chirish mumkin bo‘lgan ro‘yxat.
# Counter – elementlar sonini sanash uchun qulay.
# OrderedDict – tartibni saqlaydigan lug‘at (Python 3.7 dan boshlab oddiy dict ham tartibni saqlaydi).
# defaultdict – mavjud bo‘lmagan kalitga avtomatik qiymat beradi.
# ChainMap – bir nechta lug‘atlarni bitta ko‘rinishda birlasht


# namedtuple
# tuple ning maxsus ko‘rinishi.
# Odatda, oddiy tuple da elementlarga indeks orqali murojaat qilamiz:


# collections – Python’da maxsus va qulay ma’lumot tuzilmalar to‘plami.
# namedtuple – tuple ning qulayroq ko‘rinishi bo‘lib, indeks o‘rniga nom bilan ishlash imkonini beradi.


# misol
from collections import namedtuple

Student = namedtuple("Student", ["ism", "yosh", "baho"])

talaba1 = Student("Ali", 20, 90)
talaba2 = Student("Dilnoza", 21, 85)

print(talaba1.ism, talaba1.baho)  # Ali 90
print(talaba2)  # Student(ism='Dilnoza', yosh=21, baho=85)

# 2misol
Book = namedtuple("Book", ["sarlavha", "muallif", "yil"])

kitob1 = Book("Python Asoslari", "Olimjon", 2022)
kitob2 = Book("Dasturlash Sirlar", "Dilshod", 2021)

kitoblar = [kitob1, kitob2]

for k in kitoblar:
    print(f"{k.sarlavha} - {k.muallif} ({k.yil})")


# 3misol
Employee = namedtuple("Employee", ["ism", "lavozim", "maosh"])

x1 = Employee("Aziz", "Manager", 6000)
x2 = Employee("Malika", "Developer", 4500)
x3 = Employee("Javohir", "Tester", 5200)

xodimlar = [x1, x2, x3]

for x in xodimlar:
    if x.maosh > 5000:
        print(f"{x.ism} ({x.lavozim}) - {x.maosh}")


# 4misol
import math
Point = namedtuple("Point", ["x", "y"])

p1 = Point(2, 3)
p2 = Point(5, 7)

masofa = math.sqrt((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2)
print("Nuqtalar orasidagi masofa:", masofa)


# 5misol
Player = namedtuple("Player", ["ism", "gol", "assist"])

p1 = Player("Messi", 30, 12)
p2 = Player("Ronaldo", 28, 8)
p3 = Player("Mbappe", 35, 10)

players = [p1, p2, p3]

eng_kop = max(players, key=lambda p: p.gol)
print(f"Eng ko'p gol urgan futbolchi: {eng_kop.ism} ({eng_kop.gol} gol)")


