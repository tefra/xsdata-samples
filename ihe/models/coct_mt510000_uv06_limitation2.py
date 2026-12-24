from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_relationship_conditional import ActRelationshipConditional
from ihe.models.act_relationship_cost_tracking import (
    ActRelationshipCostTracking,
)
from ihe.models.act_relationship_has_component import (
    ActRelationshipHasComponent,
)
from ihe.models.act_relationship_has_support import ActRelationshipHasSupport
from ihe.models.act_relationship_outcome import ActRelationshipOutcome
from ihe.models.act_relationship_pertains_value import (
    ActRelationshipPertainsValue,
)
from ihe.models.act_relationship_posting import ActRelationshipPosting
from ihe.models.act_relationship_sequel import ActRelationshipSequel
from ihe.models.act_relationship_temporally_pertains import (
    ActRelationshipTemporallyPertains,
)
from ihe.models.coct_mt510000_uv06_coverage_charge import (
    CoctMt510000Uv06CoverageCharge,
)
from ihe.models.coct_mt510000_uv06_financial_participation_charge import (
    CoctMt510000Uv06FinancialParticipationCharge,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_act_relationship_document import XActRelationshipDocument
from ihe.models.x_act_relationship_entry import XActRelationshipEntry
from ihe.models.x_act_relationship_entry_relationship import (
    XActRelationshipEntryRelationship,
)
from ihe.models.x_act_relationship_external_reference import (
    XActRelationshipExternalReference,
)
from ihe.models.x_act_relationship_patient_transport import (
    XActRelationshipPatientTransport,
)
from ihe.models.x_act_relationship_pertinent_info import (
    XActRelationshipPertinentInfo,
)
from ihe.models.x_act_relationship_related_authorizations import (
    XActRelationshipRelatedAuthorizations,
)
from ihe.models.x_act_replace_or_revise import XActReplaceOrRevise
from ihe.models.x_succ_repl_prev import XSuccReplPrev

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06Limitation2:
    class Meta:
        name = "COCT_MT510000UV06.Limitation2"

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
    coverage_charge_or_financial_participation_charge: (
        CoctMt510000Uv06CoverageCharge
        | CoctMt510000Uv06FinancialParticipationCharge
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "coverageCharge",
                    "type": CoctMt510000Uv06CoverageCharge,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "financialParticipationCharge",
                    "type": CoctMt510000Uv06FinancialParticipationCharge,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: (
        ActRelationshipConditional
        | ActRelationshipHasComponent
        | ActRelationshipOutcome
        | ActRelationshipCostTracking
        | ActRelationshipPosting
        | str
        | ActRelationshipHasSupport
        | ActRelationshipTemporallyPertains
        | ActRelationshipPertainsValue
        | ActRelationshipSequel
        | XActRelationshipDocument
        | XActRelationshipEntry
        | XActRelationshipEntryRelationship
        | XActRelationshipExternalReference
        | XActRelationshipPatientTransport
        | XActRelationshipPertinentInfo
        | XActRelationshipRelatedAuthorizations
        | XActReplaceOrRevise
        | XSuccReplPrev
    ) = field(
        init=False,
        default=ActRelationshipPertainsValue.LIMIT,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"[^\s]+",
        },
    )
