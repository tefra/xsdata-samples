from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.quqi_in000003_uv01_mcci_mt000300_uv01_message import (
    QuqiIn000003Uv01McciMt000300Uv01Message,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class QuqiIn000003Uv01Type(QuqiIn000003Uv01McciMt000300Uv01Message):
    class Meta:
        name = "QUQI_IN000003UV01_Type"

    itsversion: str = field(
        init=False,
        default="XML_1.0",
        metadata={
            "name": "ITSVersion",
            "type": "Attribute",
            "required": True,
        },
    )
