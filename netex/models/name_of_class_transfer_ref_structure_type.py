from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTransferRefStructureType(StrEnum):
    ACCESS = "Access"
    CONNECTION = "Connection"
    DEFAULT_CONNECTION = "DefaultConnection"
    SITE_CONNECTION = "SiteConnection"
