from __future__ import annotations

from dataclasses import dataclass

from siri.models.navigation_path_ref_structure import (
    NavigationPathRefStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class NavigationPathRef(NavigationPathRefStructure):
    """
    Reference to a NAVIGATION PATH.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
