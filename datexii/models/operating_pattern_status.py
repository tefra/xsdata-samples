from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operation_status_enum_3 import OperationStatusEnum3
from datexii.models.public_transport_schedule import PublicTransportSchedule

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OperatingPatternStatus:
    operation_status: OperationStatusEnum3 = field(
        metadata={
            "name": "operationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    pt_schedule_update: list[PublicTransportSchedule] = field(
        default_factory=list,
        metadata={
            "name": "ptScheduleUpdate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingPatternStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern_index: int = field(
        metadata={
            "name": "operatingPatternIndex",
            "type": "Attribute",
        }
    )
