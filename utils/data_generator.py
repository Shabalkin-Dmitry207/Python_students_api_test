from faker import Faker


fake = Faker()

# генератор данных с использованием библиотеки faker
def generate_student():
    return {
        "name": fake.name(),
        "email": fake.email(),
        "phone_no": fake.numerify("+79#########"),
        "gender": fake.random_element(["male", "female"]),
        "status": 1
    }