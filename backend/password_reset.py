import os
import secrets
import hashlib
import smtplib
import logging

from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

import models
import auth
from database import get_db

router = APIRouter(prefix="/api/auth", tags=["Password recovery"])
logger = logging.getLogger(__name__)

GENERIC_RESPONSE = {
    "message": "Егер email тіркелген болса, қалпына келтіру хаты жіберіледі."
}


class ForgotPasswordRequest(BaseModel):
    email: str = Field(min_length=3, max_length=100)


class ResetPasswordRequest(BaseModel):
    token: str = Field(min_length=20, max_length=200)
    new_password: str = Field(min_length=8, max_length=128)


def check_demo_mode():
    if os.getenv("PASSWORD_RESET_MODE") != "mailpit":
        raise HTTPException(
            status_code=503,
            detail="Қалпына келтіру қызметі қосылмаған."
        )


def eligible_user(user):
    return (
        user is not None
        and user.is_active
        and not user.is_admin
        and user.email.lower().endswith("@example.com")
    )


def hash_token(token, user):
    value = token + "|" + user.email + "|" + user.password_hash
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def send_reset_email(email, token):
    link = "http://localhost:5173/reset-password#token=" + token

    msg = EmailMessage()
    msg["Subject"] = "TechStore - Құпиясөзді қалпына келтіру"
    msg["From"] = "support@techstore.local"
    msg["To"] = email

    msg.set_content(
        "Сәлеметсіз бе!\n\n"
        "TechStore аккаунтыңыздың құпиясөзін қалпына келтіру үшін "
        "төмендегі сілтемені ашыңыз:\n\n"
        + link +
        "\n\nСілтеме 15 минут жарамды және бір рет қолданылады.\n"
        "Егер бұл сұранысты жібермесеңіз, хатты елемеңіз."
    )

    with smtplib.SMTP(
        "techstore-mailpit", 1025, timeout=10
    ) as smtp:
        smtp.send_message(msg)


@router.post("/forgot-password")
def forgot_password(
    body: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    check_demo_mode()

    user = db.query(models.User).filter(
        models.User.email == body.email.strip()
    ).with_for_update().first()

    if not eligible_user(user):
        return GENERIC_RESPONSE

    now = datetime.now(timezone.utc)
    Token = models.PasswordResetToken

    recent = db.query(Token).filter(
        Token.user_id == user.id,
        Token.created_at >= now - timedelta(minutes=1)
    ).first()

    if recent:
        return GENERIC_RESPONSE

    db.query(Token).filter(
        Token.user_id == user.id,
        Token.used_at.is_(None)
    ).update({"used_at": now}, synchronize_session=False)

    token = str(user.id) + "." + secrets.token_urlsafe(32)

    record = Token(
        user_id=user.id,
        token_hash=hash_token(token, user),
        expires_at=now + timedelta(minutes=15)
    )

    recipient = user.email
    db.add(record)
    db.commit()

    try:
        send_reset_email(recipient, token)
    except Exception as exc:
        logger.warning(
            "Reset mail delivery failed: %s",
            type(exc).__name__
        )

    return GENERIC_RESPONSE


@router.post("/reset-password")
def reset_password(
    body: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    check_demo_mode()

    invalid = HTTPException(
        status_code=400,
        detail="Сілтеме жарамсыз немесе мерзімі өткен."
    )

    try:
        user_id = int(body.token.split(".", 1)[0])
        if not 0 < user_id <= 2147483647:
            raise ValueError()
    except ValueError:
        raise invalid

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).with_for_update().first()

    if not eligible_user(user):
        raise invalid

    now = datetime.now(timezone.utc)
    Token = models.PasswordResetToken

    record = db.query(Token).filter(
        Token.user_id == user.id,
        Token.token_hash == hash_token(body.token, user),
        Token.used_at.is_(None),
        Token.expires_at > now
    ).with_for_update().first()

    if record is None:
        raise invalid

    user.password_hash = auth.get_password_hash(body.new_password)

    db.query(Token).filter(
        Token.user_id == user.id,
        Token.used_at.is_(None)
    ).update({"used_at": now}, synchronize_session=False)

    db.commit()

    return {"message": "Құпиясөз сәтті өзгертілді."}
