coords = (19.33,78.8)
mixed = ("python",True,44,5.5,"python",44)

single = ("hello",)
not_a_tuple=("Hello")

print(mixed[0])
print(mixed[-1])

lat, lon = coords
print(lat)
print(lon)
print(mixed.count("python"))
print(mixed.index(44))