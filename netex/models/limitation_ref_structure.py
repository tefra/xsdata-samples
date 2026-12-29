from __future__ import annotations

from dataclasses import dataclass

from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LimitationRefStructure(VersionOfObjectRefStructure):
    """
    Type for reference to an ACCESSIBILITY LIMITATION.
    """
