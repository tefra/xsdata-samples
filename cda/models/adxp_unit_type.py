from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.address_part_type import AddressPartType
from cda.models.adxp import Adxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AdxpUnitType(Adxp):
    class Meta:
        name = "adxp.unitType"

    part_type: AddressPartType = field(
        init=False,
        default=AddressPartType.UNIT,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
