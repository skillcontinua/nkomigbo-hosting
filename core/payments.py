import hashlib
import hmac
import json
import logging
from django.conf import settings
from django.core.mail import send_mail
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

logger = logging.getLogger(__name__)


def send_order_receipt_email(kind, serial, full_name, email, title, amount_ngn, access_path):
    """Send fail-safe confirmation & permanent serial receipt to the buyer."""
    if not email:
        return False
    base_url = getattr(settings, "SITE_URL", "https://nkomigbo-hosting.onrender.com").rstrip("/")
    full_link = f"{base_url}{access_path}"
    from_email = getattr(settings, "DEFAULT_FROM_EMAIL", "Nkomigbo Archive <noreply@nkomigbo.org>")

    subject = f"[{serial}] Your Nkomigbo {kind} Receipt & Access Link"
    body = (
        f"Nnọọ {full_name},\n\n"
        f"Thank you for supporting Nkomigbo (Nko mi Igbo). Your {kind.lower()} has been verified and recorded.\n\n"
        f"• Edition / Record: {title}\n"
        f"• Permanent Serial: {serial}\n"
        f"• Amount Paid: ₦{amount_ngn:,}\n"
        f"• Direct Access & Print/PDF Link: {full_link}\n\n"
        f"Keep your serial ({serial}) safe—you can re-open or re-print your record anytime using this serial on Nkomigbo.\n\n"
        f"Daalụ,\n"
        f"Nkomigbo Research & Cultural Archive (Aba)\n"
    )
    try:
        send_mail(subject, body, from_email, [email], fail_silently=True)
        return True
    except Exception as exc:
        logger.warning("Receipt email skipped for %s: %s", serial, exc)
        return False


def fulfill_paystack_reference(reference):
    """Idempotently mark an AmuzhiCertificate or MonographOrder paid and send receipt email."""
    from amuzhi_calendar.models import AmuzhiCertificate
    from subjects.models import MonographOrder

    cert = AmuzhiCertificate.objects.filter(paystack_reference=reference).first()
    if cert:
        was_unpaid = not cert.is_paid
        if was_unpaid:
            cert.is_paid = True
            cert.save(update_fields=["is_paid"])
            send_order_receipt_email(
                kind="Amuzhi Birth Certificate",
                serial=cert.certificate_id,
                full_name=cert.full_name,
                email=cert.email,
                title=f"Igbo Birth Reckoning ({cert.market_day} • {cert.igbo_month_name}, Day {cert.igbo_day_num})",
                amount_ngn=cert.amount_ngn,
                access_path=f"/amuzhi/certificate/{cert.certificate_id}/",
            )
        return True, f"/amuzhi/certificate/{cert.certificate_id}/"

    order = MonographOrder.objects.filter(paystack_reference=reference).first()
    if order:
        was_unpaid = not order.is_paid
        if was_unpaid:
            order.is_paid = True
            order.save(update_fields=["is_paid"])
            send_order_receipt_email(
                kind="Monograph Edition",
                serial=order.order_id,
                full_name=order.full_name,
                email=order.email,
                title=order.edition_title,
                amount_ngn=order.amount_ngn,
                access_path=f"/subjects/monographs/{order.order_id}/",
            )
        return True, f"/subjects/monographs/{order.order_id}/"

    return False, ""


@csrf_exempt
def paystack_webhook_view(request):
    """Verify HMAC-SHA512 signature from Paystack (POST) or return endpoint status (GET)."""
    if request.method == "GET":
        return JsonResponse({"status": "ready", "endpoint": "Nkomigbo Paystack Webhook"})
    if request.method != "POST":
        return HttpResponse("Method not allowed", status=405)
    secret_key = getattr(settings, "PAYSTACK_SECRET_KEY", "")
    raw_body = request.body

    if secret_key:
        sig = request.headers.get("X-Paystack-Signature", "")
        computed = hmac.new(secret_key.encode("utf-8"), raw_body, hashlib.sha512).hexdigest()
        if not hmac.compare_digest(computed, sig):
            return HttpResponse("Invalid signature", status=401)

    try:
        event = json.loads(raw_body.decode("utf-8"))
    except Exception:
        return HttpResponse("Invalid JSON", status=400)

    if event.get("event") == "charge.success":
        ref = (event.get("data") or {}).get("reference", "").strip()
        if ref:
            fulfill_paystack_reference(ref)

    return JsonResponse({"status": "ok"})
