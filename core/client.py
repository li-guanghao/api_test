import requests
from typing import Optional, List, Dict

class ApiClient:
    """简单的 API 客户端封装，负责拼接 URL、管理默认请求头与连接会话。"""

    def __init__(self,base_url:str,headers:Optional[Dict[str,str]]=None,timeout: int = 10):
        # base_url: 服务端根地址，如 "https://api.example.com"，这里去掉末尾斜杠以统一格式。
        self.base_url = base_url.rstrip("/")
        # header: 初始化时传入的默认请求头字典，后续每个请求都会合并/复用。
        self.headers = headers or {}
        # timeout: 单次请求的超时时间（秒），避免请求长时间阻塞。
        self.timeout = timeout
        # Session: 复用 TCP 连接与 Cookie，提高多次请求时的性能与一致性。
        self.session = requests.Session()

    def request(self,method:str,path:str,**kwargs):
        """
        发送 HTTP 请求的统一入口。
        - method: 请求方法，如 "GET"/"POST"
        - path: 接口路径，如 "/v1/users"
        - kwargs: 透传给 requests 的参数，如 params/json/data/headers
        """
        # 将 base_url 与 path 拼接成完整 URL，调用方可传入以 "/" 开头的 path。
        url = self.base_url + path
        print("REQUEST URL:",url)

        # 从 kwargs 中取出临时 headers，避免与 requests 的参数冲突。
        extra_headers = kwargs.pop("headers",None) or {}

        # 合并默认 headers 与临时 headers，后者会覆盖同名默认项。
        merged_headers = {**self.headers,**extra_headers}

        # 通过 Session 发送请求，并使用统一的 timeout 与合并后的 headers。
        resp = self.session.request(
            method = method,
            url = url,
            headers = merged_headers,
            timeout = self.timeout,
            **kwargs
        )
        # 返回原始响应对象，交由调用方处理状态码与响应体。
        return resp 
        

    def get(self,path:str,params=None,**kwargs):
        return self.request("GET",path,params=params,**kwargs)
        
    def post(self,path:str,json=None,data=None,**kwargs):
        return self.request("POST",path,json=json,data=data,**kwargs)
        
