from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_long_hex_number import CtLongHexNumber

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocRsids:
    class Meta:
        name = "CT_DocRsids"

    rsid_root: CtLongHexNumber | None = field(
        default=None,
        metadata={
            "name": "rsidRoot",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rsid: list[CtLongHexNumber] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
