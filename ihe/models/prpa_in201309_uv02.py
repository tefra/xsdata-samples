from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.prpa_in201309_uv02_mcci_mt000100_uv01_message import (
    PrpaIn201309Uv02McciMt000100Uv01Message,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaIn201309Uv02(PrpaIn201309Uv02McciMt000100Uv01Message):
    class Meta:
        name = "PRPA_IN201309UV02"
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
