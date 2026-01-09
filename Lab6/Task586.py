n = int(input())
geo_dict = {}

for _ in range(n):
    data = input().split()
    country = data[0]
    cities = data[1:]
    
    for city in cities:
        geo_dict[city] = country

m = int(input())

for _ in range(m):
    city = input()
    print(geo_dict.get(city))
    
