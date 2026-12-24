from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_2 import OperatingHours2
from datexii.models.operating_hours_specification_versioned_reference_2 import (
    OperatingHoursSpecificationVersionedReference2,
)
from datexii.models.operating_hours_table_versioned_reference_2 import (
    OperatingHoursTableVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OperatingHoursByReference2(OperatingHours2):
    class Meta:
        name = "OperatingHoursByReference"

    operating_hours_reference: OperatingHoursSpecificationVersionedReference2 = field(
        metadata={
            "name": "operatingHoursReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    operating_hours_table_reference: (
        OperatingHoursTableVersionedReference2 | None
    ) = field(
        default=None,
        metadata={
            "name": "operatingHoursTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
