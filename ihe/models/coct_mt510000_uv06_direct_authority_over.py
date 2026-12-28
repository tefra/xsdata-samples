from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ad import Ad
from ihe.models.cd import Ce
from ihe.models.coct_mt150000_uv02_organization import (
    CoctMt150000Uv02Organization,
)
from ihe.models.coct_mt510000_uv06_direct_authority_over2 import (
    CoctMt510000Uv06DirectAuthorityOver2,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.on import On
from ihe.models.role_class_mutual_relationship import (
    RoleClassMutualRelationship,
)
from ihe.models.role_class_ontological import RoleClassOntological
from ihe.models.role_class_partitive import RoleClassPartitive
from ihe.models.role_class_passive import RoleClassPassive
from ihe.models.role_class_root_value import RoleClassRootValue
from ihe.models.role_link_type import RoleLinkType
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
class CoctMt510000Uv06DirectAuthorityOver:
    class Meta:
        name = "COCT_MT510000UV06.DirectAuthorityOver"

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
    underwriter: CoctMt510000Uv06Underwriter | None = field(
        metadata={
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
    type_code: RoleLinkType = field(
        init=False,
        default=RoleLinkType.DIRAUTH,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )


@dataclass(kw_only=True)
class CoctMt510000Uv06Underwriter:
    class Meta:
        name = "COCT_MT510000UV06.Underwriter"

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
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    name: list[On] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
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
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    underwriting_organization: CoctMt150000Uv02Organization | None = field(
        default=None,
        metadata={
            "name": "underwritingOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    scoper_organization: CoctMt150000Uv02Organization | None = field(
        default=None,
        metadata={
            "name": "scoperOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    direct_authority_over1: list[
        CoctMt510000Uv06DirectAuthorityOver2 | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "directAuthorityOver1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    direct_authority_over2: list[
        CoctMt510000Uv06DirectAuthorityOver | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "directAuthorityOver2",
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
        default=RoleClassMutualRelationship.UNDWRT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
