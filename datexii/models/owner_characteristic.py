from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.owner_type_enum_2 import OwnerTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class OwnerCharacteristic:
    owner_type: OwnerTypeEnum2 = field(
        metadata={
            "name": "ownerType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    location_of_residency: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationOfResidency",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    owner_characteristic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ownerCharacteristicExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
