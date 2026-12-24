from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gml_line_string import GmlLineString
from datexii.models.network_location import NetworkLocation
from datexii.models.openlr_linear import OpenlrLinear
from datexii.models.supplementary_positional_description import (
    SupplementaryPositionalDescription,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearLocation(NetworkLocation):
    openlr_linear: OpenlrLinear | None = field(
        default=None,
        metadata={
            "name": "openlrLinear",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    gml_line_string: GmlLineString | None = field(
        default=None,
        metadata={
            "name": "gmlLineString",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    secondary_supplementary_description: (
        SupplementaryPositionalDescription | None
    ) = field(
        default=None,
        metadata={
            "name": "secondarySupplementaryDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    linear_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
