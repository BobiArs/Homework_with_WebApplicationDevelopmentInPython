import requests
from django.conf import settings
from django.core.cache import cache

def get_all_countries():
    cached_data = cache.get('countrylayer_all_countries')
    if cached_data is not None:
        return cached_data, None

    api_key = getattr(settings, 'COUNTRYLAYER_API_KEY', '').strip()
    if not api_key:
        return [], "Не вказано COUNTRYLAYER_API_KEY у settings.py."

    url = "https://api.apilayer.net/countrylayer/v2/all"
    params = {
        "access_key": api_key
    }
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)

        try:
            data = response.json()

        except ValueError:
            preview = response.text[:150] if response.text else "Порожня відповідь"
            return [], f"Сервер повернув не JSON (HTTP {response.status_code}): {preview}"

        if isinstance(data, dict):
            if 'error' in data:
                error_info = data['error'].get('info') or data['error'].get('message') or str(data['error'])
                return [], f"Помилка API Countrylayer: {error_info}"
            if 'message' in data:
                return [], f"Помилка API Countrylayer: {data['message']}"

        if isinstance(data, list):
            cache.set('countrylayer_all_countries', data, 3600)
            return data, None

        return [], "Неочікуваний формат відповіді від API"

    except requests.RequestException as e:
        return [], f"Помилка з'єднання з API: {e}"