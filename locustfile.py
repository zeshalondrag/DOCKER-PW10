from locust import HttpUser, task, between, TaskSet, SequentialTaskSet, constant_throughput
from faker import Faker
import random

fake = Faker("ru_RU")

class GETRequests(TaskSet):
    @task(5)
    def get_products(self):
        self.client.get("/api/Products")

    @task(5)
    def get_categories(self):
        self.client.get("/api/Categories")

    @task(5)    
    def get_users(self):
        self.client.get("/api/Users")

class POSTRequests(TaskSet):
    @task(1)
    def login(self):
        self.client.post("/api/Auth/login", json={
            "email": "sanyayt1337@gmail.com",
            "password": "Zxcvb@123"
        })

    @task(1)
    def register(self):
        self.client.post("/api/Auth/register", json={
            "email": fake.email(domain="gmail.com"),
            "password": fake.password(length=8, special_chars=True, digits=True, upper_case=True, lower_case=True),
            "firstName": fake.first_name(),
            "phone": fake.phone_number()
        })

class WebsiteUser(HttpUser):
    tasks = [GETRequests, POSTRequests]
    wait_time = constant_throughput(2)