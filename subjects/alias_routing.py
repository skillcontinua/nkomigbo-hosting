import json
import pathlib
from django.http import HttpResponsePermanentRedirect
from django.urls import reverse

_ALIASES_PATH = pathlib.Path(__file__).resolve().parent / "subject_aliases.json"


def get_subject_aliases() -> dict[str, str]:
    if not _ALIASES_PATH.exists():
        return {}
    data = json.loads(_ALIASES_PATH.read_text(encoding="utf-8"))
    aliases = data.get("aliases") or {}
    return {str(k).strip(): str(v).strip() for k, v in aliases.items() if k and v}


def redirect_subject_alias_if_needed(
    request,
    slug: str,
    url_name: str = "subjects:detail",
    kwarg_name: str = "subject_slug",
):
    target = get_subject_aliases().get(slug)
    if not target or target == slug:
        return None
    url = reverse(url_name, kwargs={kwarg_name: target})
    qs = request.META.get("QUERY_STRING", "")
    if qs:
        url = f"{url}?{qs}"
    return HttpResponsePermanentRedirect(url)
