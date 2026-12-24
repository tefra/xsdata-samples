from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_area_location_reference import (
    OpenlrAreaLocationReference,
)
from datexii.models.openlr_rectangle import OpenlrRectangle

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrGridLocationReference(OpenlrAreaLocationReference):
    openlr_num_columns: int = field(
        metadata={
            "name": "openlrNumColumns",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_num_rows: int = field(
        metadata={
            "name": "openlrNumRows",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_rectangle: OpenlrRectangle = field(
        metadata={
            "name": "openlrRectangle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_grid_location_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrGridLocationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
