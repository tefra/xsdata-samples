from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_act import (
    PocdMt000040Act,
    PocdMt000040Encounter,
    PocdMt000040Observation,
    PocdMt000040ObservationMedia,
    PocdMt000040Organizer,
    PocdMt000040Procedure,
    PocdMt000040RegionOfInterest,
    PocdMt000040SubstanceAdministration,
    PocdMt000040Supply,
)
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.x_act_relationship_entry import XActRelationshipEntry

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Entry:
    class Meta:
        name = "POCD_MT000040.Entry"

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
    act: PocdMt000040Act | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    encounter: PocdMt000040Encounter | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    observation: PocdMt000040Observation | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    observation_media: PocdMt000040ObservationMedia | None = field(
        default=None,
        metadata={
            "name": "observationMedia",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    organizer: PocdMt000040Organizer | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    procedure: PocdMt000040Procedure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    region_of_interest: PocdMt000040RegionOfInterest | None = field(
        default=None,
        metadata={
            "name": "regionOfInterest",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    substance_administration: PocdMt000040SubstanceAdministration | None = (
        field(
            default=None,
            metadata={
                "name": "substanceAdministration",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
            },
        )
    )
    supply: PocdMt000040Supply | None = field(
        default=None,
        metadata={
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
    type_code: XActRelationshipEntry = field(
        default=XActRelationshipEntry.COMP,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        init=False,
        default="true",
        metadata={
            "name": "contextConductionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
