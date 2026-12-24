from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_1 import OperatingHours1
from datexii.models.operating_hours_specification_versioned_reference_1 import (
    OperatingHoursSpecificationVersionedReference1,
)
from datexii.models.operating_hours_table_versioned_reference_1 import (
    OperatingHoursTableVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHoursByReference1(OperatingHours1):
    class Meta:
        name = "OperatingHoursByReference"

    operating_hours_reference: OperatingHoursSpecificationVersionedReference1 = field(
        metadata={
            "name": "operatingHoursReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    operating_hours_table_reference: (
        OperatingHoursTableVersionedReference1 | None
    ) = field(
        default=None,
        metadata={
            "name": "operatingHoursTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
