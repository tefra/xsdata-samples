from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.address_part_type import AddressPartType
from ihe.models.adxp import Adxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AdxpDeliveryInstallationArea(Adxp):
    class Meta:
        name = "adxp.deliveryInstallationArea"

    part_type: AddressPartType = field(
        init=False,
        default=AddressPartType.DINSTA,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
