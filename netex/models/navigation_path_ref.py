from __future__ import annotations

from dataclasses import dataclass

from .site_navigation_path_ref_structure import SiteNavigationPathRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NavigationPathRef(SiteNavigationPathRefStructure):
    """
    DEPRECATED use Reference to a SIteNavigationPath v.20.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
