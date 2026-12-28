# subjects/sacred_objects_registry.py
from dataclasses import dataclass


@dataclass(frozen=True)
class SacredObjectSpec:
    slug: str
    template_name: str
    title: str


SACRED_OBJECT_SPECS: tuple[SacredObjectSpec, ...] = (
    SacredObjectSpec("nzu", "subjects/odinala/sacred_objects/nzu.html", "Nzụ: Sacred White Clay"),
    SacredObjectSpec("ose-oji", "subjects/odinala/sacred_objects/ose_oji.html", "Ose Ọjị: Alligator Pepper"),
    SacredObjectSpec("oji-origin", "subjects/odinala/sacred_objects/oji_origin.html", "The Origin of Ọjị Igbo"),
    SacredObjectSpec("ofo", "subjects/odinala/sacred_objects/ofo.html", "Ọfọ: Staff of Truth"),
    SacredObjectSpec("ikenga", "subjects/odinala/sacred_objects/ikenga.html", "Ikenga: Agency & Resolve"),
    SacredObjectSpec("nchara", "subjects/odinala/sacred_objects/nchara.html", "Nchara: Sacred Rattle"),
    SacredObjectSpec("uhie", "subjects/odinala/sacred_objects/uhie.html", "Ụhịẹ: Camwood Pigment"),
    SacredObjectSpec("edo-odo", "subjects/odinala/sacred_objects/edo_odo.html", "Èdò / Ọ̀dọ̀: Ritual Markers"),
)

SACRED_OBJECT_TEMPLATES: dict[str, SacredObjectSpec] = {
    spec.slug: spec for spec in SACRED_OBJECT_SPECS
}

# Optional legacy-slug aliases (no duplicate templates)
SACRED_OBJECT_ALIASES: dict[str, str] = {
    "odo-edo": "edo-odo",
}


def resolve_sacred_object(slug: str) -> SacredObjectSpec | None:
    canonical = SACRED_OBJECT_ALIASES.get(slug, slug)
    return SACRED_OBJECT_TEMPLATES.get(canonical)