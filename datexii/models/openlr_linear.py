from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_line_location_reference import (
    OpenlrLineLocationReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrLinear:
    first_direction: OpenlrLineLocationReference = field(
        metadata={
            "name": "firstDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    opposite_direction: OpenlrLineLocationReference | None = field(
        default=None,
        metadata={
            "name": "oppositeDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    openlr_linear_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrLinearExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
