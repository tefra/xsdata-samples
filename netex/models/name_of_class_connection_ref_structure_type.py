from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassConnectionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Connection.
    """

    CONNECTION = "Connection"
    DEFAULT_CONNECTION = "DefaultConnection"
    SITE_CONNECTION = "SiteConnection"
