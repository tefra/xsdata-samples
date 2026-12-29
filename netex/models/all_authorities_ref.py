from __future__ import annotations

from dataclasses import dataclass

from .all_authorities_ref_structure import AllAuthoritiesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AllAuthoritiesRef(AllAuthoritiesRefStructure):
    """
    Reference to all AUTHORITies.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
