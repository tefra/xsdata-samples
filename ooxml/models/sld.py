from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_slide import CtSlide

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class Sld(CtSlide):
    class Meta:
        name = "sld"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
