from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_style_sort import StStyleSort

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtStyleSort:
    class Meta:
        name = "CT_StyleSort"

    val: StStyleSort = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
