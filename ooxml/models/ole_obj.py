from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_ole_object_2 import CtOleObject2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class OleObj(CtOleObject2):
    class Meta:
        name = "oleObj"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
