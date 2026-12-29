from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_f_2 import CtF2

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtFormulas:
    class Meta:
        name = "CT_Formulas"

    f: list[CtF2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
