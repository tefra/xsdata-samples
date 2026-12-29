from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DataRoleTypeEnumeration(StrEnum):
    """
    Allowed values for Administrative Roles.

    Attributes:
        ALL:
        CREATES:
        AUGMENTS:
        VALIDATES:
        COLLECTS:
        AGGREGATES:
        DISTRIBUTES:
        SECURES:
        REDISTRIBUTES:
        SUPPORTS: +v1.2.2
        OWNS:
        OTHER:
    """

    ALL = "all"
    CREATES = "creates"
    AUGMENTS = "augments"
    VALIDATES = "validates"
    COLLECTS = "collects"
    AGGREGATES = "aggregates"
    DISTRIBUTES = "distributes"
    SECURES = "secures"
    REDISTRIBUTES = "redistributes"
    SUPPORTS = "supports"
    OWNS = "owns"
    OTHER = "other"
