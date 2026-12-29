from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_view import StView

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtView:
    class Meta:
        name = "CT_View"

    val: StView = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
