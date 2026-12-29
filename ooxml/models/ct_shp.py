from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_shp import StShp

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtShp:
    class Meta:
        name = "CT_Shp"

    val: StShp = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
