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
from ihe.models.bl import Bl
from ihe.models.coct_mt530000_uv_act_reference import (
    CoctMt530000UvActReference,
)
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.null_flavor import NullFlavor
from ihe.models.pq import Pq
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
class CoctMt530000UvSourceOf1:
    class Meta:
        name = "COCT_MT530000UV.SourceOf1"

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
    sequence_number: Int | None = field(
        default=None,
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    pause_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "pauseQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    conjunction_code: Cs | None = field(
        default=None,
        metadata={
            "name": "conjunctionCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    seperatable_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "seperatableInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    act_reference: CoctMt530000UvActReference | None = field(
        metadata={
            "name": "actReference",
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
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        }
    )
    inversion_ind: str | None = field(
        default=None,
        metadata={
            "name": "inversionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
    context_control_code: ContextControl | None = field(
        default=None,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        default="false",
        metadata={
            "name": "contextConductionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
