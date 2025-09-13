from api.base_service import BaseService


class Service(BaseService):

    def post_sign_up(self, json=None, **kwargs):
        return self.post(path='/signup', json=json, **kwargs)

    def post_sing_in(self, json=None, **kwargs):
        return self.post(path='/signin', json=json, **kwargs)

    def post_listing(self, **kwargs):
        return self.post(path='/create-listing', **kwargs)

    def edit_listing(self, id_, **kwargs):
        return self.patch(path=f'/update-offer/{id_}', **kwargs)

    def delete_listing(self, id_, **kwargs):
        return self.delete(path=f'/listings/{id_}', **kwargs)

    def get_listing(self, id_=1, **kwargs):
        return self.get(path=f'/profile/listings/{id_}', **kwargs)


qa_desk_api = Service('https://qa-desk.stand.praktikum-services.ru/api')
