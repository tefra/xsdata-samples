from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.contact_type_enum_2 import ContactTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_1 import Organisation1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ResponsibilityRoleAssignment:
    type_value: ContactTypeEnum2 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    organisation: list[Organisation1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    responsibility_role_assignment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_responsibilityRoleAssignmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
