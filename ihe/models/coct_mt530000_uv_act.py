from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.act_class import ActClass
from ihe.models.act_class_container import ActClassContainer
from ihe.models.act_class_observation import ActClassObservation
from ihe.models.act_class_procedure import ActClassProcedure
from ihe.models.act_class_root import ActClassRoot
from ihe.models.act_class_supply import ActClassSupply
from ihe.models.act_mood import ActMood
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
from ihe.models.any import AnyType
from ihe.models.bl import Bl
from ihe.models.cd import (
    Cd,
    Ce,
)
from ihe.models.coct_mt530000_uv_act_reference import (
    CoctMt530000UvActReference,
)
from ihe.models.coct_mt530000_uv_author import CoctMt530000UvAuthor
from ihe.models.coct_mt530000_uv_conditions import CoctMt530000UvConditions
from ihe.models.coct_mt530000_uv_consumable import CoctMt530000UvConsumable
from ihe.models.coct_mt530000_uv_data_enterer import CoctMt530000UvDataEnterer
from ihe.models.coct_mt530000_uv_definition import CoctMt530000UvDefinition
from ihe.models.coct_mt530000_uv_device import CoctMt530000UvDevice
from ihe.models.coct_mt530000_uv_informant import CoctMt530000UvInformant
from ihe.models.coct_mt530000_uv_location import CoctMt530000UvLocation
from ihe.models.coct_mt530000_uv_performer import CoctMt530000UvPerformer
from ihe.models.coct_mt530000_uv_product1 import CoctMt530000UvProduct1
from ihe.models.coct_mt530000_uv_product2 import CoctMt530000UvProduct2
from ihe.models.coct_mt530000_uv_record_target import (
    CoctMt530000UvRecordTarget,
)
from ihe.models.coct_mt530000_uv_reference_range import (
    CoctMt530000UvReferenceRange,
)
from ihe.models.coct_mt530000_uv_responsible_party2 import (
    CoctMt530000UvResponsibleParty2,
)
from ihe.models.coct_mt530000_uv_source_of1 import CoctMt530000UvSourceOf1
from ihe.models.coct_mt530000_uv_subject1 import CoctMt530000UvSubject1
from ihe.models.coct_mt530000_uv_subject2 import CoctMt530000UvSubject2
from ihe.models.coct_mt530000_uv_verifier import CoctMt530000UvVerifier
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.ivl_int import IvlInt
from ihe.models.ivl_pq import IvlPq
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.pq import Pq
from ihe.models.rto_pq_pq import RtoPqPq
from ihe.models.rto_qty_qty import RtoQtyQty
from ihe.models.st import St
from ihe.models.sxcm_ts import SxcmTs
from ihe.models.ts import Ts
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
from ihe.models.x_clinical_statement_act_mood import XClinicalStatementActMood
from ihe.models.x_clinical_statement_encounter_mood import (
    XClinicalStatementEncounterMood,
)
from ihe.models.x_clinical_statement_observation_mood import (
    XClinicalStatementObservationMood,
)
from ihe.models.x_clinical_statement_procedure_mood import (
    XClinicalStatementProcedureMood,
)
from ihe.models.x_clinical_statement_substance_mood import (
    XClinicalStatementSubstanceMood,
)
from ihe.models.x_clinical_statement_supply_mood import (
    XClinicalStatementSupplyMood,
)
from ihe.models.x_succ_repl_prev import XSuccReplPrev

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt530000UvAct:
    class Meta:
        name = "COCT_MT530000UV.Act"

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
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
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
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "priorityCode",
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
    uncertainty_code: Ce | None = field(
        default=None,
        metadata={
            "name": "uncertaintyCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
    class_code: ActClassRoot = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: XClinicalStatementActMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt530000UvEncounter:
    class Meta:
        name = "COCT_MT530000UV.Encounter"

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
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "priorityCode",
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
    admission_referral_source_code: Ce | None = field(
        default=None,
        metadata={
            "name": "admissionReferralSourceCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    length_of_stay_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "lengthOfStayQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    discharge_disposition_code: Ce | None = field(
        default=None,
        metadata={
            "name": "dischargeDispositionCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    pre_admit_test_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "preAdmitTestInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    special_courtesies_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "specialCourtesiesCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    special_arrangement_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "specialArrangementCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
        default=ActClass.ENC,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: XClinicalStatementEncounterMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CoctMt530000UvObservation:
    class Meta:
        name = "COCT_MT530000UV.Observation"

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
    derivation_expr: St | None = field(
        default=None,
        metadata={
            "name": "derivationExpr",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "priorityCode",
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
    repeat_number: IvlInt | None = field(
        default=None,
        metadata={
            "name": "repeatNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    uncertainty_code: Ce | None = field(
        default=None,
        metadata={
            "name": "uncertaintyCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    value: AnyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    interpretation_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "interpretationCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    method_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "methodCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    target_site_code: list[Cd] = field(
        default_factory=list,
        metadata={
            "name": "targetSiteCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    reference_range: list[CoctMt530000UvReferenceRange | None] = field(
        default_factory=list,
        metadata={
            "name": "referenceRange",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
    class_code: ActClassObservation = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: XClinicalStatementObservationMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt530000UvProcedure:
    class Meta:
        name = "COCT_MT530000UV.Procedure"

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
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "priorityCode",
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
    interruptible_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "interruptibleInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    uncertainty_code: Ce | None = field(
        default=None,
        metadata={
            "name": "uncertaintyCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    method_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "methodCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    approach_site_code: list[Cd] = field(
        default_factory=list,
        metadata={
            "name": "approachSiteCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    target_site_code: list[Cd] = field(
        default_factory=list,
        metadata={
            "name": "targetSiteCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    device: list[CoctMt530000UvDevice | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    product: list[CoctMt530000UvProduct2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
    class_code: ActClassProcedure = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: XClinicalStatementProcedureMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt530000UvComponent:
    class Meta:
        name = "COCT_MT530000UV.Component"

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
    seperatable_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "seperatableInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    choice: (
        CoctMt530000UvObservation
        | CoctMt530000UvSubstanceAdministration
        | CoctMt530000UvSupply
        | CoctMt530000UvProcedure
        | CoctMt530000UvEncounter
        | CoctMt530000UvAct
        | CoctMt530000UvOrganizer
        | CoctMt530000UvActReference
        | None
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "observation",
                    "type": ForwardRef("CoctMt530000UvObservation"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "substanceAdministration",
                    "type": ForwardRef(
                        "CoctMt530000UvSubstanceAdministration"
                    ),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "supply",
                    "type": ForwardRef("CoctMt530000UvSupply"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "procedure",
                    "type": ForwardRef("CoctMt530000UvProcedure"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "encounter",
                    "type": ForwardRef("CoctMt530000UvEncounter"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "act",
                    "type": CoctMt530000UvAct,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "organizer",
                    "type": ForwardRef("CoctMt530000UvOrganizer"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "actReference",
                    "type": CoctMt530000UvActReference,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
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
    context_control_code: ContextControl | None = field(
        default=None,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        default="true",
        metadata={
            "name": "contextConductionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt530000UvOrganizer:
    class Meta:
        name = "COCT_MT530000UV.Organizer"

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
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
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
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "priorityCode",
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
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    component: list[CoctMt530000UvComponent | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
    class_code: ActClassContainer = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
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


@dataclass(kw_only=True)
class CoctMt530000UvSourceOf2:
    class Meta:
        name = "COCT_MT530000UV.SourceOf2"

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
    choice: (
        CoctMt530000UvObservation
        | CoctMt530000UvSubstanceAdministration
        | CoctMt530000UvSupply
        | CoctMt530000UvProcedure
        | CoctMt530000UvEncounter
        | CoctMt530000UvAct
        | CoctMt530000UvOrganizer
        | None
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "observation",
                    "type": CoctMt530000UvObservation,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "substanceAdministration",
                    "type": ForwardRef(
                        "CoctMt530000UvSubstanceAdministration"
                    ),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "supply",
                    "type": ForwardRef("CoctMt530000UvSupply"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "procedure",
                    "type": CoctMt530000UvProcedure,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "encounter",
                    "type": CoctMt530000UvEncounter,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "act",
                    "type": CoctMt530000UvAct,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "organizer",
                    "type": CoctMt530000UvOrganizer,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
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
    context_control_code: ContextControl = field(
        default=ContextControl.AN,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        default="true",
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


@dataclass(kw_only=True)
class CoctMt530000UvSourceOf3:
    class Meta:
        name = "COCT_MT530000UV.SourceOf3"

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
    choice: (
        CoctMt530000UvObservation
        | CoctMt530000UvSubstanceAdministration
        | CoctMt530000UvSupply
        | CoctMt530000UvProcedure
        | CoctMt530000UvEncounter
        | CoctMt530000UvAct
        | CoctMt530000UvOrganizer
        | None
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "observation",
                    "type": CoctMt530000UvObservation,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "substanceAdministration",
                    "type": ForwardRef(
                        "CoctMt530000UvSubstanceAdministration"
                    ),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "supply",
                    "type": ForwardRef("CoctMt530000UvSupply"),
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "procedure",
                    "type": CoctMt530000UvProcedure,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "encounter",
                    "type": CoctMt530000UvEncounter,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "act",
                    "type": CoctMt530000UvAct,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "organizer",
                    "type": CoctMt530000UvOrganizer,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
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
    context_control_code: ContextControl = field(
        default=ContextControl.AN,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        default="true",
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


@dataclass(kw_only=True)
class CoctMt530000UvSubstanceAdministration:
    class Meta:
        name = "COCT_MT530000UV.SubstanceAdministration"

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
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: Ce | None = field(
        default=None,
        metadata={
            "name": "priorityCode",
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
    repeat_number: IvlInt | None = field(
        default=None,
        metadata={
            "name": "repeatNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    route_code: Ce | None = field(
        default=None,
        metadata={
            "name": "routeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    approach_site_code: list[Cd] = field(
        default_factory=list,
        metadata={
            "name": "approachSiteCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    dose_quantity: IvlPq | None = field(
        default=None,
        metadata={
            "name": "doseQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    rate_quantity: IvlPq | None = field(
        default=None,
        metadata={
            "name": "rateQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    dose_check_quantity: list[RtoQtyQty] = field(
        default_factory=list,
        metadata={
            "name": "doseCheckQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    max_dose_quantity: RtoPqPq | None = field(
        default=None,
        metadata={
            "name": "maxDoseQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    administration_unit_code: Ce | None = field(
        default=None,
        metadata={
            "name": "administrationUnitCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    consumable: CoctMt530000UvConsumable | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
        default=ActClass.SBADM,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: XClinicalStatementSubstanceMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt530000UvSupply:
    class Meta:
        name = "COCT_MT530000UV.Supply"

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
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    availability_time: Ts | None = field(
        default=None,
        metadata={
            "name": "availabilityTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "priorityCode",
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
    repeat_number: IvlInt | None = field(
        default=None,
        metadata={
            "name": "repeatNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    independent_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "independentInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_code: Ce | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    quantity: Pq | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    expected_use_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "expectedUseTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    subject: list[CoctMt530000UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    product: list[CoctMt530000UvProduct1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    record_target: CoctMt530000UvRecordTarget | None = field(
        default=None,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    responsible_party: list[CoctMt530000UvResponsibleParty2 | None] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    performer: list[CoctMt530000UvPerformer | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    author: list[CoctMt530000UvAuthor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    data_enterer: CoctMt530000UvDataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    informant: list[CoctMt530000UvInformant | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    verifier: list[CoctMt530000UvVerifier | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: list[CoctMt530000UvLocation | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    definition: CoctMt530000UvDefinition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    conditions: list[CoctMt530000UvConditions | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of1: list[CoctMt530000UvSourceOf1 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    source_of2: list[CoctMt530000UvSourceOf3 | None] = field(
        default_factory=list,
        metadata={
            "name": "sourceOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: CoctMt530000UvSubject1 | None = field(
        default=None,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    target_of: list[CoctMt530000UvSourceOf2 | None] = field(
        default_factory=list,
        metadata={
            "name": "targetOf",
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
    class_code: ActClassSupply = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: XClinicalStatementSupplyMood = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
