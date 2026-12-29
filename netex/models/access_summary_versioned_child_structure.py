from __future__ import annotations

from dataclasses import dataclass, field

from .access_feature_enumeration import AccessFeatureEnumeration
from .entity_in_version_structure import VersionedChildStructure
from .transition_enumeration import TransitionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessSummaryVersionedChildStructure(VersionedChildStructure):
    """
    Type for ACCESS SUMMARY.

    Attributes:
        access_feature_type: Type of access feature, e.g. lift, stairs,
        count: Count of feature, e.g. number of lifts, stairs.
        transition: Nature of access feature transition e.g. up or down.
    """

    class Meta:
        name = "AccessSummary_VersionedChildStructure"

    access_feature_type: AccessFeatureEnumeration = field(
        metadata={
            "name": "AccessFeatureType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    count: int = field(
        metadata={
            "name": "Count",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    transition: TransitionEnumeration | None = field(
        default=None,
        metadata={
            "name": "Transition",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
