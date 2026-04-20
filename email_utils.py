import traceback
from email.message import EmailMessage

import aiosmtplib
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates

from config import settings

app = FastAPI()
templates = Jinja2Templates(directory="templates")

#the purpose of the below function is to send email to the user using aiosmtplib and Jinja2 templates. It takes the following parameters:
# to_email: the email address of the recipient
# subject: the subject of the email
# plain_text_body: the plain text version of the email body (not used in this implementation, but can be included for compatibility with email clients that do not support HTML)
# template_name: the name of the Jinja2 template to use for rendering the email body
# html_content: the HTML content of the email body (not used in this implementation, but can be included for compatibility with email clients that do not support HTML)
# context: a dictionary of variables to pass to the Jinja2 template for rendering the email body

#the below logic works as below:
#1. Render the email body using Jinja2 template and the provided context
#2. Create the email message using the EmailMessage class from the email module and set the From, To, Subject headers and the email body (in HTML format)
#3. Send the email using the aiosmtplib library, which allows for asynchronous sending of emails. The SMTP server configuration is taken from the settings defined in the config module, including the server hostname,
# port, username, password and whether to use TLS for the connection.


async def send_email(
    to_email: str,
    subject: str,
    template_name: str,
    plain_text_body: str,
    html_content: str | None = None,
    context=None,
) -> None:

    # Render the email body using Jinja2 template
    if context is None:
        context = {}
    email_body = templates.get_template(template_name).render(context)

    # Create the email message
    message = EmailMessage()
    message["From"] = settings.mail_from
    message["To"] = to_email
    message["Subject"] = subject
    message.set_content(plain_text_body)
    message.set_content(email_body, subtype="html")

    # Send the email using aiosmtplib
    try:
        print(
            f"[EMAIL] Sending to={to_email} via {settings.mail_server}:{settings.mail_port}"
        )
        await aiosmtplib.send(
            message,
            hostname=settings.mail_server,
            port=settings.mail_port,
            username=settings.mail_username if settings.mail_username else None,
            password=settings.mail_password.get_secret_value() or None,
            start_tls=settings.mail_use_tls,
        )
        print(f"[EMAIL] ✅ Email sent successfully to {to_email}")
    except Exception as e:
        print(f"[EMAIL] ❌ Failed to send email to {to_email}: {e}")
        traceback.print_exc()


async def send_password_reset_email(
    to_email: str,
    username: str,
    token: str,
    subject: str = "Password Reset Request",  # ← default so callers don't need to pass it
) -> None:

    reset_link = f"{settings.frontend_url}/resetpassword?token={token}"
    context = {"reset_link": reset_link, "username": username}

    plain_text = f"""Hi {username}
You requested a password reset. Click the link below to reset your password:
{reset_link}
The link will expire in 1 hour.
If you did not request this password reset, please ignore this email.
Best regards,
FastAPI
"""

    await send_email(
        to_email=to_email,
        subject=subject,
        template_name="email/reset_password_email.html",
        plain_text_body=plain_text,
        context=context,
    )
