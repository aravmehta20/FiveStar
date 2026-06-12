from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SMS_TEMPLATE_DIR = PROJECT_ROOT / "sms_message_templates"

EMAIL_TEMPLATE_DIR = PROJECT_ROOT / "email_message_templates"
EMAIL_BODY_TEMPLATE_DIR = EMAIL_TEMPLATE_DIR / "body_message_templates"
EMAIL_SUBJECT_TEMPLATE_DIR = EMAIL_TEMPLATE_DIR / "subject_message_templates"


def render_sms_template(template_name, variables):
    template_path = SMS_TEMPLATE_DIR / f"{template_name}.txt"

    if not template_path.exists():
        raise FileNotFoundError(f"SMS template not found: {template_path}")

    return template_path.read_text(encoding="utf-8").format(**variables)


def render_email_body_template(template_name, variables):
    template_path = EMAIL_BODY_TEMPLATE_DIR / f"{template_name}.html"

    if not template_path.exists():
        raise FileNotFoundError(f"Email body template not found: {template_path}")

    return template_path.read_text(encoding="utf-8").format(**variables)


def render_email_subject_template(template_name, variables):
    template_path = EMAIL_SUBJECT_TEMPLATE_DIR / f"{template_name}.txt"

    if not template_path.exists():
        raise FileNotFoundError(f"Email subject template not found: {template_path}")

    return template_path.read_text(encoding="utf-8").format(**variables)