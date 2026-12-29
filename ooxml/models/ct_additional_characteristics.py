from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_characteristic import CtCharacteristic

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/characteristics"
)


@dataclass(kw_only=True)
class CtAdditionalCharacteristics:
    class Meta:
        name = "CT_AdditionalCharacteristics"

    characteristic: list[CtCharacteristic] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/characteristics",
        },
    )
