from drf_spectacular.extensions import OpenApiAuthenticationExtension
from rest_framework.authentication import SessionAuthentication


class UnauthenticatedSessionAuthentication(SessionAuthentication):
    """Kirilmagan so'rovga 403 o'rniga 401 qaytaradi (kelishuv bo'yicha)."""

    def authenticate_header(self, request):
        return "Session"


class UnauthenticatedSessionAuthenticationScheme(OpenApiAuthenticationExtension):
    target_class = "apps.common.authentication.UnauthenticatedSessionAuthentication"
    name = "sessionAuth"

    def get_security_definition(self, auto_schema):
        return {"type": "apiKey", "in": "cookie", "name": "sessionid"}
