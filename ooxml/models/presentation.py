from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_presentation import CtPresentation

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class Presentation(CtPresentation):
    class Meta:
        name = "presentation"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
