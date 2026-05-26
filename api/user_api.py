class UserApi:
    def __init__(self, client):
        self.client = client

    def get_user(self,user_id:int,headers = None):
        return self.client.get(f"/users/{user_id}",headers=headers)