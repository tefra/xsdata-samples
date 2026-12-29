from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGenericPathLinkRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GenericPathLink.
    """

    DECK_PATH_LINK = "DeckPathLink"
    OFF_SITE_PATH_LINK = "OffSitePathLink"
    PATH_LINK = "PathLink"
    SITE_PATH_LINK = "SitePathLink"
