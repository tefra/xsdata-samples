from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_has_component import (
    ActRelationshipHasComponent,
)
from ihe.models.coct_mt290000_uv06_specimen_collection_event import (
    CoctMt290000Uv06SpecimenCollectionEvent,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt290000Uv06Component2:
    class Meta:
        name = "COCT_MT290000UV06.Component2"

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
    specimen_collection_event: (
        CoctMt290000Uv06SpecimenCollectionEvent | None
    ) = field(
        metadata={
            "name": "specimenCollectionEvent",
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
    type_code: ActRelationshipHasComponent = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
