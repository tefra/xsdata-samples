from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.address_part_type import AddressPartType
from ihe.models.adxp import Adxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AdxpPostBox(Adxp):
    class Meta:
        name = "adxp.postBox"

    part_type: AddressPartType = field(
        init=False,
        default=AddressPartType.POB,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
