from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ad import Ad
from ihe.models.cd import Ce
from ihe.models.coct_mt150003_uv03_organization import (
    CoctMt150003Uv03Organization,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_mt201302_uv02_covered_party import (
    PrpaMt201302Uv02CoveredParty,
)
from ihe.models.prpa_mt201302_uv02_patient_id import PrpaMt201302Uv02PatientId
from ihe.models.prpa_mt201302_uv02_patient_patient_non_person_living_subject import (
    PrpaMt201302Uv02PatientPatientNonPersonLivingSubject,
)
from ihe.models.prpa_mt201302_uv02_patient_patient_person import (
    PrpaMt201302Uv02PatientPatientPerson,
)
from ihe.models.prpa_mt201302_uv02_patient_status_code import (
    PrpaMt201302Uv02PatientStatusCode,
)
from ihe.models.prpa_mt201302_uv02_subject4 import PrpaMt201302Uv02Subject4
from ihe.models.role_class_mutual_relationship import (
    RoleClassMutualRelationship,
)
from ihe.models.role_class_ontological import RoleClassOntological
from ihe.models.role_class_partitive import RoleClassPartitive
from ihe.models.role_class_passive import RoleClassPassive
from ihe.models.role_class_root_value import RoleClassRootValue
from ihe.models.tel import Tel
from ihe.models.x_accommodation_requestor_role import (
    XAccommodationRequestorRole,
)
from ihe.models.x_document_entry_subject import XDocumentEntrySubject
from ihe.models.x_document_subject import XDocumentSubject
from ihe.models.x_information_recipient_role import XInformationRecipientRole
from ihe.models.x_role_class_accommodation_requestor import (
    XRoleClassAccommodationRequestor,
)
from ihe.models.x_role_class_coverage import XRoleClassCoverage
from ihe.models.x_role_class_coverage_invoice import XRoleClassCoverageInvoice
from ihe.models.x_role_class_credentialed_entity import (
    XRoleClassCredentialedEntity,
)
from ihe.models.x_role_class_payee_policy_relationship import (
    XRoleClassPayeePolicyRelationship,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02Patient:
    class Meta:
        name = "PRPA_MT201302UV02.Patient"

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
    id: list[PrpaMt201302Uv02PatientId] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    addr: list[Ad] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    telecom: list[Tel] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: PrpaMt201302Uv02PatientStatusCode | None = field(
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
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
    very_important_person_code: Ce | None = field(
        default=None,
        metadata={
            "name": "veryImportantPersonCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    patient_person_or_patient_non_person_living_subject: (
        PrpaMt201302Uv02PatientPatientPerson
        | PrpaMt201302Uv02PatientPatientNonPersonLivingSubject
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "patientPerson",
                    "type": PrpaMt201302Uv02PatientPatientPerson,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "patientNonPersonLivingSubject",
                    "type": PrpaMt201302Uv02PatientPatientNonPersonLivingSubject,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    provider_organization: CoctMt150003Uv03Organization | None = field(
        default=None,
        metadata={
            "name": "providerOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of: list[PrpaMt201302Uv02Subject4 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    covered_party_of: list[PrpaMt201302Uv02CoveredParty | None] = field(
        default_factory=list,
        metadata={
            "name": "coveredPartyOf",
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
    class_code: (
        RoleClassMutualRelationship
        | RoleClassPassive
        | str
        | RoleClassOntological
        | RoleClassPartitive
        | RoleClassRootValue
        | XAccommodationRequestorRole
        | XDocumentEntrySubject
        | XDocumentSubject
        | XInformationRecipientRole
        | XRoleClassAccommodationRequestor
        | XRoleClassCoverage
        | XRoleClassCoverageInvoice
        | XRoleClassCredentialedEntity
        | XRoleClassPayeePolicyRelationship
    ) = field(
        init=False,
        default=RoleClassMutualRelationship.PAT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"[^\s]+",
        },
    )
