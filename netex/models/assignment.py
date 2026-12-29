from __future__ import annotations

from dataclasses import dataclass

from .assignment_version_structure import AssignmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Assignment(AssignmentVersionStructure):
    """
    A set of properties to be applied to an another element.

    It has a name and an order.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
