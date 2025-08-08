from fastapi import APIRouter, HTTPException
from app.schemas.contact import ContactForm
from app.services.recaptcha import verify_recaptcha
from app.services.email import send_contact_email, send_auto_reply

router = APIRouter(prefix="/contact", tags=["Contact"])

@router.post("/")
async def submit_contact(form: ContactForm):
    # Validar reCAPTCHA
    if not verify_recaptcha(form.recaptcha_token):
        raise HTTPException(status_code=400, detail="reCAPTCHA inválido o score demasiado bajo")

    # Enviar correo interno
    admin_status = send_contact_email(form.name, form.email, form.message)
    if admin_status >= 400:
        raise HTTPException(status_code=500, detail="Error al enviar correo interno")

    # Enviar confirmación al usuario
    user_status = send_auto_reply(form.email, form.name)
    if user_status >= 400:
        raise HTTPException(status_code=500, detail="Error al enviar confirmación al usuario")

    return {"message": "Formulario enviado correctamente ✅"}
