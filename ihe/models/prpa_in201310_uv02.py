from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.prpa_in201310_uv02_mcci_mt000300_uv01_message import (
    PrpaIn201310Uv02McciMt000300Uv01Message,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaIn201310Uv02(PrpaIn201310Uv02McciMt000300Uv01Message):
    class Meta:
        name = "PRPA_IN201310UV02"
        namespace = "urn:hl7-org:v3"

    itsversion: str = field(
        init=False,
        default="XML_1.0",
        metadata={
            "name": "ITSVersion",
            "type": "Attribute",
            "required": True,
        },
    )
