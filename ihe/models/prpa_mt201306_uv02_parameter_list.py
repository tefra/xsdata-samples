from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_mt201306_uv02_living_subject_administrative_gender import (
    PrpaMt201306Uv02LivingSubjectAdministrativeGender,
)
from ihe.models.prpa_mt201306_uv02_living_subject_birth_place_address import (
    PrpaMt201306Uv02LivingSubjectBirthPlaceAddress,
)
from ihe.models.prpa_mt201306_uv02_living_subject_birth_place_name import (
    PrpaMt201306Uv02LivingSubjectBirthPlaceName,
)
from ihe.models.prpa_mt201306_uv02_living_subject_birth_time import (
    PrpaMt201306Uv02LivingSubjectBirthTime,
)
from ihe.models.prpa_mt201306_uv02_living_subject_deceased_time import (
    PrpaMt201306Uv02LivingSubjectDeceasedTime,
)
from ihe.models.prpa_mt201306_uv02_living_subject_id import (
    PrpaMt201306Uv02LivingSubjectId,
)
from ihe.models.prpa_mt201306_uv02_living_subject_name import (
    PrpaMt201306Uv02LivingSubjectName,
)
from ihe.models.prpa_mt201306_uv02_mothers_maiden_name import (
    PrpaMt201306Uv02MothersMaidenName,
)
from ihe.models.prpa_mt201306_uv02_other_ids_scoping_organization import (
    PrpaMt201306Uv02OtherIdsScopingOrganization,
)
from ihe.models.prpa_mt201306_uv02_patient_address import (
    PrpaMt201306Uv02PatientAddress,
)
from ihe.models.prpa_mt201306_uv02_patient_status_code import (
    PrpaMt201306Uv02PatientStatusCode,
)
from ihe.models.prpa_mt201306_uv02_patient_telecom import (
    PrpaMt201306Uv02PatientTelecom,
)
from ihe.models.prpa_mt201306_uv02_principal_care_provider_id import (
    PrpaMt201306Uv02PrincipalCareProviderId,
)
from ihe.models.prpa_mt201306_uv02_principal_care_provision_id import (
    PrpaMt201306Uv02PrincipalCareProvisionId,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201306Uv02ParameterList:
    class Meta:
        name = "PRPA_MT201306UV02.ParameterList"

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
    living_subject_administrative_gender: list[
        PrpaMt201306Uv02LivingSubjectAdministrativeGender | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectAdministrativeGender",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_birth_place_address: list[
        PrpaMt201306Uv02LivingSubjectBirthPlaceAddress | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectBirthPlaceAddress",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_birth_place_name: list[
        PrpaMt201306Uv02LivingSubjectBirthPlaceName | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectBirthPlaceName",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_birth_time: list[
        PrpaMt201306Uv02LivingSubjectBirthTime | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectBirthTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_deceased_time: list[
        PrpaMt201306Uv02LivingSubjectDeceasedTime | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectDeceasedTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_id: list[PrpaMt201306Uv02LivingSubjectId | None] = field(
        default_factory=list,
        metadata={
            "name": "livingSubjectId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    living_subject_name: list[PrpaMt201306Uv02LivingSubjectName | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "livingSubjectName",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    mothers_maiden_name: list[PrpaMt201306Uv02MothersMaidenName | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "mothersMaidenName",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    other_ids_scoping_organization: list[
        PrpaMt201306Uv02OtherIdsScopingOrganization | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "otherIDsScopingOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    patient_address: list[PrpaMt201306Uv02PatientAddress | None] = field(
        default_factory=list,
        metadata={
            "name": "patientAddress",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    patient_status_code: list[PrpaMt201306Uv02PatientStatusCode | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "patientStatusCode",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    patient_telecom: list[PrpaMt201306Uv02PatientTelecom | None] = field(
        default_factory=list,
        metadata={
            "name": "patientTelecom",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    principal_care_provider_id: list[
        PrpaMt201306Uv02PrincipalCareProviderId | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "principalCareProviderId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    principal_care_provision_id: list[
        PrpaMt201306Uv02PrincipalCareProvisionId | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "principalCareProvisionId",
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
