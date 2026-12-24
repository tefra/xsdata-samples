from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_restriction_type_enum_2 import (
    AccessRestrictionTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AccessRestriction(TypeOfRegulation):
    access_restriction_type: AccessRestrictionTypeEnum2 = field(
        metadata={
            "name": "accessRestrictionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    access_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
