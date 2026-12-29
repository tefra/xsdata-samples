from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StatusEnumeration(StrEnum):
    """
    Indicates whether the ENTITY this annotates is available for use.

    Use of this attribute allows entities to be retired without deleting
    the details from the dataset.

    Attributes:
        ACTIVE: Entity is active.
        INACTIVE: Entity is inactive.
        OTHER: Entity is still active but is in the process of being
            made inactive.
    """

    ACTIVE = "active"
    INACTIVE = "inactive"
    OTHER = "other"
