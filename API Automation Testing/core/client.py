import requests

class ApiClient:
    def __int__(self,base_url,headers=None,timeout=10):
        self.base_url = base_url
        self.headers = headers or {}
        self.timeout = timeout

    def request(self,method,url,**kwargs):
        full_url = self.base_url + url
        response = requests.request(
            method = method,
            url = full_url,
            headers = self.headers,
            timeout = self.timeout,
            **kwargs
        )
        return response
    def get(self,url,params = None):
        return self.request("get",url,params = params)
    
    def post(self,url,json=None,data=None):
        return self.request("post",url,json=json,data=data)
    
