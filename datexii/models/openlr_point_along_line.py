from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_base_point_location import OpenlrBasePointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrPointAlongLine(OpenlrBasePointLocation):
    openlr_point_along_line_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrPointAlongLineExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
