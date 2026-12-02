import time
import json
from datetime import datetime
from django.shortcuts import redirect
from django.http import HttpResponse

class RulesAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        allowed_paths = ['/rules/', '/admin/']

        if not request.path.startswith('/static/') and request.path not in allowed_paths:

            if request.COOKIES.get('accepted_rules') != 'true':
                return redirect('rules_page')

        return self.get_response(request)

class RateLimitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/static/'):
            return self.get_response(request)

        now = time.time()
        raw_data = request.COOKIES.get('rate_limit_data')
        timestamps = []

        if raw_data:
            try:
                timestamps = json.loads(raw_data)

            except (json.JSONDecodeError, TypeError):
                timestamps = []

        timestamps = [i for i in timestamps if now - i < 60]

        if len(timestamps) >= 10:
            return HttpResponse(
                "<h1>429 Too Many Requests</h1>"
                "<p>Перевищено ліміт: максимум 10 запитів на хвилину. Зачекайте трохи та оновіть сторінку</p>",
                status=429,
            )

        timestamps.append(now)

        resp = self.get_response(request)
        resp.set_cookie('rate_limit_data', json.dumps(timestamps), max_age=60)
        return resp

class VisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/static/') or request.path == '/favicon.ico':
            return self.get_response(request)

        current_count = request.COOKIES.get('visit_count')
        new_count = int(current_count) + 1 if (current_count and current_count.isdigit()) else 1
        current_time_str = datetime.now().strftime('%d.%m.%Y %H:%M:%S')

        resp = self.get_response(request)

        max_age_30_days = 30 * 24 * 60 * 60
        resp.set_cookie('visit_count', str(new_count), max_age = max_age_30_days)
        resp.set_cookie('last_visit', current_time_str, max_age = max_age_30_days)

        return resp