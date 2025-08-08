from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from app.config import settings

def send_contact_email(name: str, email: str, message: str):
    """Envía un correo interno al administrador con los datos del formulario."""
    sg = SendGridAPIClient(settings.SENDGRID_API_KEY)

    content = f"""
    Nuevo contacto desde el formulario web:

    Nombre: {name}
    Email: {email}

    Mensaje:
    {message}
    """

    mail = Mail(
        from_email=settings.EMAIL_FROM,
        to_emails=settings.EMAIL_TO,  # Correo interno (administrador)
        subject="Nuevo contacto desde Cabo Tours",
        plain_text_content=content
    )

    response = sg.send(mail)
    print("Correo interno enviado:", response.status_code)
    return response.status_code


def send_auto_reply(to_email: str, user_name: str):
    """Envía una confirmación automática al usuario."""
    sg = SendGridAPIClient(settings.SENDGRID_API_KEY)

    subject = "Gracias por contactarnos – Cabo Tours Sport Fishing"
    content = f"""
    Hola {user_name},

    ¡Gracias por escribirnos! Hemos recibido tu mensaje correctamente 
    y nuestro equipo te responderá en un plazo de 24-48 horas.

    Mientras tanto, puedes visitar nuestro sitio web para conocer más sobre nuestros tours:
    🌐 https://www.cabotourscr.com
    📱 WhatsApp: +506 60606060

    ¡Gracias por confiar en Cabo Tours Sport Fishing!

    Atentamente,
    El equipo de Cabo Tours
    """

    mail = Mail(
        from_email=settings.EMAIL_FROM,  # remitente validado
        to_emails=to_email,             # Email del usuario
        subject=subject,
        plain_text_content=content
    )

    response = sg.send(mail)
    print("Correo automático enviado:", response.status_code)
    return response.status_code
