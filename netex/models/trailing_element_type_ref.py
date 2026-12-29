from __future__ import annotations

from dataclasses import dataclass

from .trailing_element_type_ref_structure import (
    TrailingElementTypeRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrailingElementTypeRef(TrailingElementTypeRefStructure):
    """
    Reference to a TRAILING ELEMENT TYPE. v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
