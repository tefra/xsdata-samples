from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTransferRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Transfer.
    """

    ACCESS = "Access"
    CONNECTION = "Connection"
    DEFAULT_CONNECTION = "DefaultConnection"
    SITE_CONNECTION = "SiteConnection"
