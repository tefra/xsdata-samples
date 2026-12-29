from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ContainmentEnumeration(StrEnum):
    """
    Classification of containment.

    Attributes:
        INLINE: This is a definition of a new entity.
        BY_REFERENCE: This is a deletion of an existing entity.
        BY_VERSIONED_REFERENCE:
        BOTH:
    """

    INLINE = "inline"
    BY_REFERENCE = "byReference"
    BY_VERSIONED_REFERENCE = "byVersionedReference"
    BOTH = "both"
