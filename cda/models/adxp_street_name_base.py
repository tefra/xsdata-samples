from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.address_part_type import AddressPartType
from cda.models.adxp import Adxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AdxpStreetNameBase(Adxp):
    class Meta:
        name = "adxp.streetNameBase"

    part_type: AddressPartType = field(
        init=False,
        default=AddressPartType.STB,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
