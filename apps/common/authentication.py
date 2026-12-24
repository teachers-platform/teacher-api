from rest_framework.authentication import SessionAuthentication


class UnauthenticatedSessionAuthentication(SessionAuthentication):
    """Kirilmagan so'rovga 403 o'rniga 401 qaytaradi (kelishuv bo'yicha)."""

    def authenticate_header(self, request):
        return "Session"
