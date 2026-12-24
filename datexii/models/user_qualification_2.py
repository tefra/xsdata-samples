from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.user_type_enum_4 import UserTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class UserQualification2:
    class Meta:
        name = "UserQualification"

    user_group: UserTypeEnum4 = field(
        metadata={
            "name": "userGroup",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    user_qualification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_userQualificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
