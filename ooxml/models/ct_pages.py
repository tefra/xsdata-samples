from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pcdscpage import CtPcdscpage

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPages:
    class Meta:
        name = "CT_Pages"

    page: list[CtPcdscpage] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
            "max_occurs": 4,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
