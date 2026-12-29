from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_h import CtH

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtHandles:
    class Meta:
        name = "CT_Handles"

    h: list[CtH] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
