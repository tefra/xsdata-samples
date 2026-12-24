from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_intended_recipient import (
    PocdMt000040IntendedRecipient,
)
from cda.models.x_information_recipient import XInformationRecipient

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040InformationRecipient:
    class Meta:
        name = "POCD_MT000040.InformationRecipient"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    intended_recipient: PocdMt000040IntendedRecipient = field(
        metadata={
            "name": "intendedRecipient",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: XInformationRecipient = field(
        default=XInformationRecipient.PRCP,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
