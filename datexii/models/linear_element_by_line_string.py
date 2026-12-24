from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gml_line_string import GmlLineString
from datexii.models.linear_element import LinearElement

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearElementByLineString(LinearElement):
    gml_line_string: GmlLineString = field(
        metadata={
            "name": "gmlLineString",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    linear_element_by_line_string_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearElementByLineStringExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
