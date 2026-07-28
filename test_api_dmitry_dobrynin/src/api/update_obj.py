import requests
import allure

from test_api_dmitry_dobrynin.src.api.base_endpoint import BaseEndpoint


class UpdateObj(BaseEndpoint):

    @allure.step('Полное обновление данных')
    def put_obj(self, body, id_obj):
        self.id = id_obj
        self.response = requests.put(
            f"{self.URL}/{self.id}",
            json=body
        )
        return self.response

    @allure.step('Частичное изменение объекта методом PATCH')
    def patch_obj(self, body, id_obj):
        self.id = id_obj
        self.response = requests.patch(
            f"{self.URL}/{self.id}",
            json=body
        )
        return self.response
