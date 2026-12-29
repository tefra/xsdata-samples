from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_presentation_properties import CtPresentationProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class PresentationPr(CtPresentationProperties):
    class Meta:
        name = "presentationPr"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
