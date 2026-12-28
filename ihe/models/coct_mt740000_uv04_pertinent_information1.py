from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_cost_tracking import (
    ActRelationshipCostTracking,
)
from ihe.models.act_relationship_has_support import ActRelationshipHasSupport
from ihe.models.act_relationship_pertains_value import (
    ActRelationshipPertainsValue,
)
from ihe.models.act_relationship_posting import ActRelationshipPosting
from ihe.models.act_relationship_temporally_pertains import (
    ActRelationshipTemporallyPertains,
)
from ihe.models.coct_mt740000_uv04_oral_health_substance_administration import (
    CoctMt740000Uv04OralHealthSubstanceAdministration,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt740000Uv04PertinentInformation1:
    class Meta:
        name = "COCT_MT740000UV04.PertinentInformation1"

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
    oral_health_substance_administration: (
        CoctMt740000Uv04OralHealthSubstanceAdministration | None
    ) = field(
        metadata={
            "name": "oralHealthSubstanceAdministration",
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
    type_code: (
        ActRelationshipCostTracking
        | ActRelationshipPosting
        | str
        | ActRelationshipHasSupport
        | ActRelationshipTemporallyPertains
        | ActRelationshipPertainsValue
    ) = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        }
    )
