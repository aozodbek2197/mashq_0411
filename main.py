# # 1-misol
# numbers = [-2, -1, 0, 1, 2, 3, 4]
# musbat_kvadrat = [n**2 for n in numbers if n > 0]
# print(musbat_kvadrat)
# # 2-misol
# sonlar = [n for n in range(1, 51) if n % 3 == 0]
# print(sonlar)
# # 3-misol
# matn = input("Matn kiriting: ")
# katta_harfli = [harf.upper() for harf in matn]
# print(katta_harfli)
# # 4-misol
# numbers = [2, 5, 8, 3, 10, 6]
# katta_5 = [n for n in numbers if n > 5]
# print(katta_5)
# # 5-misol
# tub_sonlar = [n for n in range(2, 101) if all(n % i != 0 for i in range(2, int(n**0.5)+1))]
# print(tub_sonlar)
# # 6-misol
# matn = input("Matn kiriting: ")
# unlilar = [harf for harf in matn if harf.lower() in 'aeiou']
# print(unlilar)
# # 7-misol
# royxat = [2, 4, 6, 8]
# natija = [royxat[i] * i for i in range(len(royxat))]
# print(natija)
# # 8-misol
# sonlar = [int(x) for x in input("Raqamlar kiriting (bo‘sh joy bilan): ").split()]
# juftlar = [n * 2 for n in sonlar if n % 2 == 0]
# print(juftlar)
# # 9-misol
# satrlar = ["salom", "hi", "python", "kitob", "a"]
# uzunlar = [s for s in satrlar if len(s) >= 5]
# print(uzunlar)
# # 10-misol
# toq_kvadrat = [n**2 for n in range(1, 21) if n % 2 != 0]
# print(toq_kvadrat)
