from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt230100_uv_medicine import CoctMt230100UvMedicine
from ihe.models.coct_mt230100_uv_subject1 import CoctMt230100UvSubject1
from ihe.models.coct_mt230100_uv_subject2 import CoctMt230100UvSubject2
from ihe.models.coct_mt230100_uv_subject3 import CoctMt230100UvSubject3
from ihe.models.coct_mt230100_uv_subject7 import CoctMt230100UvSubject7
from ihe.models.coct_mt230100_uv_subject22 import CoctMt230100UvSubject22
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_mutual_relationship import (
    RoleClassMutualRelationship,
)
from ihe.models.role_class_ontological import RoleClassOntological
from ihe.models.role_class_partitive import RoleClassPartitive
from ihe.models.role_class_passive import RoleClassPassive
from ihe.models.role_class_root_value import RoleClassRootValue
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
class CoctMt230100UvMedication:
    class Meta:
        name = "COCT_MT230100UV.Medication"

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
    administerable_medicine: CoctMt230100UvMedicine | None = field(
        metadata={
            "name": "administerableMedicine",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    subject_of1: list[CoctMt230100UvSubject2 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of2: list[CoctMt230100UvSubject1 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of3: list[CoctMt230100UvSubject22 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf3",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of4: list[CoctMt230100UvSubject3 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf4",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of5: CoctMt230100UvSubject7 | None = field(
        default=None,
        metadata={
            "name": "subjectOf5",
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
        default=RoleClassPassive.ADMM,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
