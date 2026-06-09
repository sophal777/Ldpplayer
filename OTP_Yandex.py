import imaplib
import email
import re
from email.header import decode_header


def get_yandex_otp(email_address, app_password, sender="facebook", digits="5,8"):
    try:
        imap = imaplib.IMAP4_SSL("imap.yandex.com", 993)
        imap.login(email_address, app_password)
        imap.select("INBOX")

        status, messages = imap.search(None, f'(FROM "{sender}")')
        email_ids = messages[0].split()

        for msg_id in reversed(email_ids):
            status, data = imap.fetch(msg_id, "(RFC822)")
            msg = email.message_from_bytes(data[0][1])

            subject, encoding = decode_header(msg.get("Subject", ""))[0]
            if isinstance(subject, bytes):
                subject = subject.decode(encoding or "utf-8", errors="ignore")

            match = re.search(rf"\b\d{{{digits}}}\b", subject)
            if match:
                imap.logout()
                return match.group()

        imap.logout()
        return None

    except Exception as e:
        print("Yandex OTP error:", e)
        return None
