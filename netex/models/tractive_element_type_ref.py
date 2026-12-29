from __future__ import annotations

from dataclasses import dataclass

from .tractive_element_type_ref_structure import (
    TractiveElementTypeRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveElementTypeRef(TractiveElementTypeRefStructure):
    """
    Reference to a TRACTIVE ELEMENT TYPE. v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
