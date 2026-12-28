from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt230100_uv_manufactured_product import (
    CoctMt230100UvManufacturedProduct,
)
from ihe.models.cs import Cs
from ihe.models.entity_class_container import EntityClassContainer
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.pq import Pq
from ihe.models.role_class_mutual_relationship import (
    RoleClassMutualRelationship,
)
from ihe.models.role_class_ontological import RoleClassOntological
from ihe.models.role_class_partitive import RoleClassPartitive
from ihe.models.role_class_passive import RoleClassPassive
from ihe.models.role_class_root_value import RoleClassRootValue
from ihe.models.rto_qty_qty import RtoQtyQty
from ihe.models.st import St
from ihe.models.tn import Tn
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
class CoctMt230100UvPackagedMedicine:
    class Meta:
        name = "COCT_MT230100UV.PackagedMedicine"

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
    id: Ii | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    name: list[Tn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    form_code: Ce | None = field(
        default=None,
        metadata={
            "name": "formCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    lot_number_text: St | None = field(
        default=None,
        metadata={
            "name": "lotNumberText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    capacity_quantity: Pq | None = field(
        default=None,
        metadata={
            "name": "capacityQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    cap_type_code: Ce | None = field(
        default=None,
        metadata={
            "name": "capTypeCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    as_manufactured_product: list[CoctMt230100UvManufacturedProduct | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "asManufacturedProduct",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    as_super_content: CoctMt230100UvSuperContent | None = field(
        default=None,
        metadata={
            "name": "asSuperContent",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    sub_content: CoctMt230100UvSubContent | None = field(
        default=None,
        metadata={
            "name": "subContent",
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
    class_code: EntityClassContainer = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    determiner_code: EntityDeterminer = field(
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CoctMt230100UvSubContent:
    class Meta:
        name = "COCT_MT230100UV.SubContent"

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
    quantity: RtoQtyQty | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    contained_packaged_medicine: CoctMt230100UvPackagedMedicine | None = field(
        default=None,
        metadata={
            "name": "containedPackagedMedicine",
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
        default=RoleClassPartitive.CONT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )


@dataclass(kw_only=True)
class CoctMt230100UvSuperContent:
    class Meta:
        name = "COCT_MT230100UV.SuperContent"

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
    quantity: RtoQtyQty | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    container_packaged_medicine: CoctMt230100UvPackagedMedicine | None = field(
        metadata={
            "name": "containerPackagedMedicine",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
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
        default=RoleClassPartitive.CONT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
