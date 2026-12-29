from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_sdt_date_mapping_type import StSdtDateMappingType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtDateMappingType:
    class Meta:
        name = "CT_SdtDateMappingType"

    val: StSdtDateMappingType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
