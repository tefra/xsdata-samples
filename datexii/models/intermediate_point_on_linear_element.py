from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.referent import Referent

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class IntermediatePointOnLinearElement:
    class Meta:
        name = "_IntermediatePointOnLinearElement"

    referent: Referent = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
