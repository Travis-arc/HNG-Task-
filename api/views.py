from django.http import JsonResponse
import requests
from datetime import datetime


def profile_endpoint(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        response = requests.get('https://catfact.ninja/fact', timeout=5)
        cat_fact = response.json()['fact']
    except requests.exceptions.RequestException:
        cat_fact = "Cats are amazing creatures! (Cat Facts API is temporarily unavailable)"

    timestamp = datetime.now().isoformat() + 'Z'

    response_data = {
        "status": "success",
        "user": {
            "email": "cosmasdavid23@gmail.com",
            "name": "Emenike Cosmas Chibuike",
            "stack": "Python/Django"
        },
        "timestamp": timestamp,
        "fact": cat_fact
    }

    return JsonResponse(response_data)


def home_view(request):
    return JsonResponse({
        "message": "Your API is running!",
        "endpoints": {"/me": "Get profile with cat fact"}
    })