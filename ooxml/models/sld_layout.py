from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_slide_layout import CtSlideLayout

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class SldLayout(CtSlideLayout):
    class Meta:
        name = "sldLayout"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
