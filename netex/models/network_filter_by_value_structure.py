from __future__ import annotations

from dataclasses import dataclass, field

from .network_filter_by_value_group_places import (
    NetworkFilterByValueGroupPlaces,
)
from .network_ref import NetworkRef
from .object_filter_by_value_structure import ObjectFilterByValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkFilterByValueStructure(ObjectFilterByValueStructure):
    """
    Specifies values to filter by reference value, rather than frame.

    Attributes:
        network_ref:
        places: Return all site elements for given place.
    """

    network_ref: NetworkRef | None = field(
        default=None,
        metadata={
            "name": "NetworkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    places: NetworkFilterByValueGroupPlaces | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
