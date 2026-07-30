from locust import task, HttpUser, between
from random import choice
from faker import Faker

fake = Faker()


class ObjUser(HttpUser):

    base_path = '/object'
    lst_obj = list()

    wait_time = between(0.1, 0.3)

    def on_start(self):
        response = self.client.post(
            self.base_path,
            json={
                "name": fake.sentence(nb_words=3),
                "data": {
                    "color": fake.color(),
                    "size": choice(['small', 'medium', 'large'])
                    }
                }
        )
        self.lst_obj.append(str(response.json()['id']))

    @task(3)
    def get_all_posts(self):
        self.client.get(self.base_path)

    @task(3)
    def get_one_post(self):
        if self.lst_obj:
            id = choice(self.lst_obj)
            self.client.get(f"{self.base_path}/{id}", name="/object/[id]")

    @task(2)
    def post_a_post(self):
        response = self.client.post(
            self.base_path,
            json={
                "name": fake.sentence(nb_words=3),
                "data": {
                    "color": fake.color(),
                    "size": choice(['small', 'medium', 'large'])
                    }
                }
        )
        self.lst_obj.append(str(response.json()['id']))

    @task(1)
    def put_a_post(self):

        if self.lst_obj:
            id = choice(self.lst_obj)
            self.client.put(
                f"{self.base_path}/{id}",
                json={
                    "name": fake.sentence(nb_words=3),
                    "data": {
                        "color": fake.color(),
                        "size": choice(['small', 'medium', 'large'])
                        }
                    }, name="/object/[id]"
            )

    @task(1)
    def patch_a_post(self):
        if self.lst_obj:
            id = choice(self.lst_obj)
            self.client.patch(
                f"{self.base_path}/{id}",
                json={
                    "name": fake.sentence(nb_words=3)
                    }, name="/object/[id]"
            )

    @task(1)
    def delete_a_post(self):
        if self.lst_obj:
            id = self.lst_obj.pop()
            self.client.delete(f"{self.base_path}/{id}", name="/object/[id]")

    def on_stop(self):
        while self.lst_obj:
            id = self.lst_obj.pop()
            self.client.delete(f"{self.base_path}/{id}", name="/object/[id]")
