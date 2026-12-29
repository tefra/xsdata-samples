from __future__ import annotations

from dataclasses import dataclass

from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VersionOfObjectRef(VersionOfObjectRefStructure):
    """
    Reference to a NeTEx Object . i.e. concrete instance of an ENTITY may
    include a version.

    Implements a one to one relationship by reference.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
