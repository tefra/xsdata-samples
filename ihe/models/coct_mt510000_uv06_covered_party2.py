from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt510000_uv06_covered_party import (
    CoctMt510000Uv06CoveredParty,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_type import ParticipationType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06CoveredParty2:
    class Meta:
        name = "COCT_MT510000UV06.CoveredParty2"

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
    covered_party: CoctMt510000Uv06CoveredParty | None = field(
        metadata={
            "name": "coveredParty",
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
    type_code: ParticipationType = field(
        default=ParticipationType.COV,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
    negation_ind: str = field(
        default="true",
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
