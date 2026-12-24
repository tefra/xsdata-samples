from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.ivl_ts import IvlTs
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_assigned_entity import PocdMt000040AssignedEntity
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.x_service_event_performer import XServiceEventPerformer

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Performer1:
    class Meta:
        name = "POCD_MT000040.Performer1"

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
    function_code: Ce | None = field(
        default=None,
        metadata={
            "name": "functionCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    time: IvlTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    assigned_entity: PocdMt000040AssignedEntity = field(
        metadata={
            "name": "assignedEntity",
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
    type_code: XServiceEventPerformer = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
