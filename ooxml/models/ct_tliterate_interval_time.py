from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tltime_indefinite import StTltimeIndefinite

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTliterateIntervalTime:
    class Meta:
        name = "CT_TLIterateIntervalTime"

    val: int | StTltimeIndefinite = field(
        metadata={
            "type": "Attribute",
        }
    )
