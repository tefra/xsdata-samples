from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class GmlLineString:
    pos_list: str = field(
        metadata={
            "name": "posList",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "pattern": r"^(?:[-+]?[0-9]*\.?[0-9]+([\t\n\r ][-+]?[0-9]*\.?[0-9]+){3,})$",
        }
    )
    gml_line_string_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gmlLineStringExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    srs_dimension: int | None = field(
        default=None,
        metadata={
            "name": "srsDimension",
            "type": "Attribute",
        },
    )
    srs_name: str | None = field(
        default=None,
        metadata={
            "name": "srsName",
            "type": "Attribute",
            "max_length": 1024,
        },
    )
