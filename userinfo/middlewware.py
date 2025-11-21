import jwt

class RoleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth = request.headers.get("Authorization", "")

        if auth.startswith("Bearer "):
            token = auth.split(" ")[1]
            decoded = jwt.decode(token, options={"verify_signature": False})
            request.role = decoded.get("app_metadata", {}).get("role", None)
        else:
            request.role = None

        return self.get_response(request)
