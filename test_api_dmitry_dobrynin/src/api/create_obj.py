import requests
import allure

from test_api_dmitry_dobrynin.src.api.base_endpoint import BaseEndpoint


class PostObj(BaseEndpoint):

    @allure.step('Создание объекта')
    def post_a_obj(self, data):
        self.title_obj, self.color, self.size = data
        body = {
            "name": self.title_obj,
            "data": {
                "color": self.color,
                "size": self.size
            }
        }
        self.response = requests.post(self.URL, json=body)
        self.id = self.response.json()['id']
        return self.response
