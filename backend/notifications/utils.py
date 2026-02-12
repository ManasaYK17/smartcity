from django.core.mail import send_mail
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


def send_resolution_notification(user_email: str, complaint):
    """Send email (and stub SMS) to user notifying complaint resolution."""
    if not user_email:
        return False
    subject = f"Your complaint #{complaint.id} has been resolved"
    body = f"Hello,\n\nYour complaint (ID: {complaint.id}) titled '{complaint.title or ''}' has been marked resolved.\n\nThanks,\nSmartCity Team"
    try:
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [user_email])
    except Exception:
        logger.exception('Failed to send resolution email')
        return False
    # SMS stub: in production integrate with SMS gateway
    try:
        send_sms_stub(user_email, f"Complaint #{complaint.id} resolved")
    except Exception:
        pass
    return True


def send_police_alert_notification(police_email: str, alert):
    """Send email to police station about violence alert."""
    if not police_email:
        return False
    subject = f"Violence Alert #{alert.id} — Confidence {alert.confidence}"
    body = f"A violence alert was detected at location {alert.latitude},{alert.longitude} with confidence {alert.confidence}.\nAlert ID: {alert.id}\nPlease review the attached video."
    try:
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [police_email])
    except Exception:
        logger.exception('Failed to send police alert email')
        return False
    return True


def send_sms_stub(dest, message):
    # Placeholder for SMS gateway integration (log for now)
    logger.info('SMS to %s: %s', dest, message)
