from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_view_properties import CtViewProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class ViewPr(CtViewProperties):
    class Meta:
        name = "viewPr"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
