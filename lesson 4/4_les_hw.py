lst = [1, 2, 3, 4, 5, 6]
print(lst)

lst2 = [10, 20]
lst3 = lst + lst2
print(lst3)

lst3.pop(6)
print(lst3)

sum = 0
for i in lst3:
    sum += i
print(sum)


lst4 = []
for s in lst3:
    lst4.append(s*2)
print(lst4)

tpl = ("apple", "banana", "orange")
print(tpl)
print(tpl[0] ,tpl[1], tpl[2])

tpl2 = ("5", "4", "3")
print(tpl2)
tpl3 = ("1", "2", "3")
print(tpl3)

tpl4 = tpl2 + tpl3
print(tpl4)

dct1 = {"name" : "Kilian Bron",
       "age" : 32,
       "sport" : "Enduro/Freeride MTB ride",
       "country" : "France"}

print(dct1)

dct2 = {"будинок дивних дітей" : "2012",
        "5та хвиля": "2013" }

print(dct2)

dct3 = {"Чорний обеліск":"1956"}
print(dct3)

dct2.update(dct3)
print(dct2)

countries = {
    "Ukraine" : "Kyiv",
    "France" : "Paris",
    "Brazil" : "Brazil",
    "Niderland" : "Amsterdam",
    "Canada" : "Ottawa"
}

choose = input("select a country: ")

if choose in countries:
    print(countries[choose])
else:
    print("invalid country")