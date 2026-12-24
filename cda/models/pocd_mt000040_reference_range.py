from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.act_relationship_type import ActRelationshipType
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_observation_range import (
    PocdMt000040ObservationRange,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040ReferenceRange:
    class Meta:
        name = "POCD_MT000040.ReferenceRange"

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
    observation_range: PocdMt000040ObservationRange = field(
        metadata={
            "name": "observationRange",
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
    type_code: ActRelationshipType = field(
        init=False,
        default=ActRelationshipType.REFV,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
