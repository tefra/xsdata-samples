from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt530000_uv_manufactured_product import (
    CoctMt530000UvManufacturedProduct,
)
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_target_device import ParticipationTargetDevice

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvDevice:
    class Meta:
        name = "COCT_MT530000UV.Device"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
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
    manufactured_product: CoctMt530000UvManufacturedProduct | None = field(
        metadata={
            "name": "manufacturedProduct",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: ParticipationTargetDevice = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
    context_control_code: ContextControl | None = field(
        default=None,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
