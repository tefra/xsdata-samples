from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gml_line_string import GmlLineString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class GmlLinearRing(GmlLineString):
    gml_linear_ring_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gmlLinearRingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
