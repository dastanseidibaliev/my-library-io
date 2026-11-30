pet_0 = {'animal': 'cat', 'owner': 'Alex'}
pet_1 = {'animal': 'dog', 'owner': 'John'}
pet_2 = {'animal': 'parrot', 'owner': 'Mike'}

pets = [pet_0, pet_1, pet_2]

for pet in pets:
    print(pet)





favorite_places = {
    'Alex': ['Bishkek', 'Osh'],
    'John': ['Issyk-Kul', 'Naryn'],
    'Mike': ['Karakol', 'Talas', 'Batken']
}

for name, places in favorite_places.items():
    print(f"\n{name}'s favorite places:")

    for place in places:
        print(f"\t{place}")



favorite_numbers = {
    'Alex': [5, 10, 15],
    'John': [7, 21],
    'Mike': [3, 9, 12]
}

for name, numbers in favorite_numbers.items():
    print(f"\n{name}'s favorite numbers:")

    for number in numbers:
        print(number)




cities = {
    'Bishkek': {
        'country': 'Kyrgyzstan',
        'population': 1000000,
        'fact': 'Capital of Kyrgyzstan'
    },
    'Paris': {
        'country': 'France',
        'population': 2000000,
        'fact': 'Eiffel Tower'
    },
    'Tokyo': {
        'country': 'Japan',
        'population': 14000000,
        'fact': 'Capital of Japan'
    }
}

for city, info in cities.items():
    print(f"\nCity: {city}")
    print(f"Country: {info['country']}")
    print(f"Population: {info['population']}")
    print(f"Fact: {info['fact']}")






cities = {
    'Bishkek': {
        'country': 'Kyrgyzstan',
        'places': ['Ala-Too', 'Osh Bazaar']
    },
    'Paris': {
        'country': 'France',
        'places': ['Eiffel Tower', 'Louvre']
    },
    'Tokyo': {
        'country': 'Japan',
        'places': ['Tokyo Tower', 'Shibuya']
    }
}

for city, info in cities.items():
    print(f"\nCity: {city}")
    print(f"Country: {info['country']}")
    print("Places:")

    for place in info['places']:
        print(f"\t{place}")