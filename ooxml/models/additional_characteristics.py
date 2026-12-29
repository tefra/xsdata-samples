from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_additional_characteristics import (
    CtAdditionalCharacteristics,
)

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/characteristics"
)


@dataclass(kw_only=True)
class AdditionalCharacteristics(CtAdditionalCharacteristics):
    class Meta:
        name = "additionalCharacteristics"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/characteristics"
