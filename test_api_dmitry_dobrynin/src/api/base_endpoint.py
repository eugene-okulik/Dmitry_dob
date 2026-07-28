from test_api_dmitry_dobrynin.src.enums.global_enums import ErrorMessages


class BaseEndpoint():

    URL = 'http://objapi.course.qa-practice.com/object'
    response = None
    id = None
    title_obj = None
    color = None
    size = None

    def check_status_code_200(self):
        assert self.response.status_code == 200, ErrorMessages.WRONG_STATUS_CODE.value

    def check_body_name(self, name):
        assert self.response.json()['name'] == name, ErrorMessages.WRONG_TITLE.value

    def check_data_body(self, data):
        assert self.response.json()['data'] == data, ErrorMessages.WRONG_BODY.value

    def check_body(self):
        assert self.response.json() == {
            'data': {'color': self.color, 'size': self.size},
            'id': self.id,
            'name': self.title_obj
        }, ErrorMessages.WRONG_BODY.value

    def check_id(self):
        assert str(self.response.json()['id']) == str(self.id), ErrorMessages.WRONG_ID.value
