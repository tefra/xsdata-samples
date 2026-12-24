from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class import ActClass
from ihe.models.act_mood import ActMood
from ihe.models.cd import (
    Cd,
    Ce,
)
from ihe.models.coct_mt510000_uv06_author2 import CoctMt510000Uv06Author2
from ihe.models.coct_mt510000_uv06_coverage2 import CoctMt510000Uv06Coverage2
from ihe.models.coct_mt510000_uv06_covered_party2 import (
    CoctMt510000Uv06CoveredParty2,
)
from ihe.models.coct_mt510000_uv06_definition3 import (
    CoctMt510000Uv06Definition3,
)
from ihe.models.coct_mt510000_uv06_holder import CoctMt510000Uv06Holder
from ihe.models.coct_mt510000_uv06_limitation import CoctMt510000Uv06Limitation
from ihe.models.coct_mt510000_uv06_limitation3 import (
    CoctMt510000Uv06Limitation3,
)
from ihe.models.coct_mt510000_uv06_primary_performer import (
    CoctMt510000Uv06PrimaryPerformer,
)
from ihe.models.coct_mt510000_uv06_replacement_of import (
    CoctMt510000Uv06ReplacementOf,
)
from ihe.models.coct_mt510000_uv06_responsible_party2 import (
    CoctMt510000Uv06ResponsibleParty2,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06PolicyOrProgram:
    class Meta:
        name = "COCT_MT510000UV06.PolicyOrProgram"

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
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Cd | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    confidentiality_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "confidentialityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    covered_party: CoctMt510000Uv06CoveredParty2 | None = field(
        metadata={
            "name": "coveredParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
    )
    holder: CoctMt510000Uv06Holder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: CoctMt510000Uv06ResponsibleParty2 | None = field(
        default=None,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    primary_performer: list[CoctMt510000Uv06PrimaryPerformer | None] = field(
        default_factory=list,
        metadata={
            "name": "primaryPerformer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt510000Uv06Author2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt510000Uv06Definition3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    replacement_of: CoctMt510000Uv06ReplacementOf | None = field(
        default=None,
        metadata={
            "name": "replacementOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    limitation1: list[CoctMt510000Uv06Limitation3 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    limitation2: list[CoctMt510000Uv06Limitation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    coverage_of: list[CoctMt510000Uv06Coverage2 | None] = field(
        default_factory=list,
        metadata={
            "name": "coverageOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: ActClass = field(
        init=False,
        default=ActClass.COV,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: ActMood = field(
        init=False,
        default=ActMood.EVN,
        metadata={
            "name": "moodCode",
            "type": "Attribute",
            "required": True,
        },
    )
