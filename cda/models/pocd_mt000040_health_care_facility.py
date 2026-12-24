from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.identified_by import IdentifiedBy
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_organization import PocdMt000040Organization
from cda.models.pocd_mt000040_place import PocdMt000040Place
from cda.models.role_class_service_delivery_location import (
    RoleClassServiceDeliveryLocation,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040HealthCareFacility:
    class Meta:
        name = "POCD_MT000040.HealthCareFacility"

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
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    identified_by: list[IdentifiedBy] = field(
        default_factory=list,
        metadata={
            "name": "identifiedBy",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    location: PocdMt000040Place | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    service_provider_organization: PocdMt000040Organization | None = field(
        default=None,
        metadata={
            "name": "serviceProviderOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassServiceDeliveryLocation = field(
        default=RoleClassServiceDeliveryLocation.SDLOC,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
