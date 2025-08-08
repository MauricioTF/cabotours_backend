import requests
from app.config import settings

def verify_recaptcha(token: str, min_score: float = 0.5, expected_action: str = "submit") -> bool:
    """Verifica el token de Google reCAPTCHA v3 y valida el score mínimo."""
    url = "https://www.google.com/recaptcha/api/siteverify"
    data = {
        "secret": settings.RECAPTCHA_SECRET_KEY,
        "response": token
    }
    response = requests.post(url, data=data)
    result = response.json()

    # Debug opcional (ver la respuesta de Google)
    print("reCAPTCHA result:", result)

    # Validar respuesta y score mínimo
    return (
        result.get("success", False)
        and result.get("score", 0) >= min_score
        and result.get("action") == expected_action
    )
