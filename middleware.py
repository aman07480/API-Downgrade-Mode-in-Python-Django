from django.utils.deprecation import MiddlewareMixin
from django.db import connection
from django.core.cache import cache

class DowngradeModeMiddleware(MiddlewareMixin):
    def process_request(self, request):
        try:
            connection.cursor()   # DB ping
            request.db_alive = True
        except Exception:
            request.db_alive = False
