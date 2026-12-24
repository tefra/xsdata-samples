from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.intermediate_point_on_linear_element import (
    IntermediatePointOnLinearElement,
)
from datexii.models.linear_element import LinearElement
from datexii.models.referent import Referent

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearElementByPoints(LinearElement):
    start_point_of_linear_element: Referent = field(
        metadata={
            "name": "startPointOfLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    intermediate_point_on_linear_element: list[
        IntermediatePointOnLinearElement
    ] = field(
        default_factory=list,
        metadata={
            "name": "intermediatePointOnLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    end_point_of_linear_element: Referent = field(
        metadata={
            "name": "endPointOfLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    linear_element_by_points_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearElementByPointsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
