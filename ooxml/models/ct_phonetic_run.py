from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPhoneticRun:
    class Meta:
        name = "CT_PhoneticRun"

    t: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    sb: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    eb: int = field(
        metadata={
            "type": "Attribute",
        }
    )
