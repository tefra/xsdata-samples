from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_last_location_reference_point import (
    OpenlrLastLocationReferencePoint,
)
from datexii.models.openlr_location_reference_point import (
    OpenlrLocationReferencePoint,
)
from datexii.models.openlr_offsets import OpenlrOffsets

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrLineLocationReference:
    openlr_location_reference_point: list[OpenlrLocationReferencePoint] = (
        field(
            default_factory=list,
            metadata={
                "name": "openlrLocationReferencePoint",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
                "min_occurs": 1,
            },
        )
    )
    openlr_last_location_reference_point: OpenlrLastLocationReferencePoint = (
        field(
            metadata={
                "name": "openlrLastLocationReferencePoint",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            }
        )
    )
    openlr_offsets: OpenlrOffsets | None = field(
        default=None,
        metadata={
            "name": "openlrOffsets",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    openlr_line_location_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrLineLocationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
