from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGenericNavigationPathRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GenericNavigationPath.
    """

    DECK_NAVIGATION_PATH = "DeckNavigationPath"
    NAVIGATION_PATH = "NavigationPath"
    SITE_NAVIGATION_PATH = "SiteNavigationPath"
