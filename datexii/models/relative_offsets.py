from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from datexii.models.assigned_right_time_relative import (
    AssignedRightTimeRelative,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RelativeOffsets(AssignedRightTimeRelative):
    earliest_start_relative: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "earliestStartRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    latest_start_relative: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "latestStartRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    earliest_end_relative: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "earliestEndRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    latest_end_relative: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "latestEndRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    relative_offsets_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_relativeOffsetsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
