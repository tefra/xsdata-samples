from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.distance_along_linear_element import (
    DistanceAlongLinearElement,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.referent import Referent

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class DistanceFromLinearElementReferent(DistanceAlongLinearElement):
    distance_along: float = field(
        metadata={
            "name": "distanceAlong",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    from_referent: Referent = field(
        metadata={
            "name": "fromReferent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    towards_referent: Referent | None = field(
        default=None,
        metadata={
            "name": "towardsReferent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    distance_from_linear_element_referent_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_distanceFromLinearElementReferentExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
