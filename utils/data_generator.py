from faker import Faker
import random

fake = Faker()


class DataGenerator:

    @staticmethod
    def generate_user():

        username = fake.user_name() + str(random.randint(1000,9999))

        password = "Test12345"

        return {

            "first_name": fake.first_name(),

            "last_name": fake.last_name(),

            "address": fake.street_address(),

            "city": fake.city(),

            "state": fake.state(),

            "zip_code": fake.postcode(),

            "phone": fake.phone_number(),

            "ssn": str(random.randint(100000000,999999999)),

            "username": username,

            "password": password

        }