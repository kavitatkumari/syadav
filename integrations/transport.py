"""Guard all copied service Sessions. Imported only for later integration use."""
import requests
from .guard import ApprovalRequired, consume, request

class GuardedSession(requests.Session):
    def __init__(self, provider):
        super().__init__()
        self.provider = provider
        self.trust_env = False  # ignore ambient proxy/netrc transport configuration

    def request(self, method, url, **kwargs):
        if kwargs.get("data") is not None or kwargs.get("files") is not None:
            raise ApprovalRequired("Only JSON bodies supported; multipart/raw upload needs a reviewed adapter")
        if kwargs.get("verify") is False or kwargs.get("proxies") or kwargs.get("cert"):
            raise ApprovalRequired("Custom transport configuration refused")
        consume(request(self.provider, method, url, json_body=kwargs.get("json"), params=kwargs.get("params")))
        kwargs["allow_redirects"] = False
        kwargs["verify"] = True
        response = super().request(method, url, **kwargs)
        if 300 <= response.status_code < 400:
            raise ApprovalRequired("Redirect refused; request approval was consumed")
        return response
