from faker import Faker

def fake_people(count=5):
    """faker: генерує випадкових українських людей."""
    fake = Faker("uk_UA")
    return [
        {
            "name": fake.name(),
            "age": fake.random_int(min=18, max=60),
            "city": fake.city_name(),
        }
        for _ in range(count)
    ]
