
class UserApi:
    def __init__(self,client):
        self.client = client

    def get_user(self,user_id):
        return self.client.get(f"/user/{user_id}")