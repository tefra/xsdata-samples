from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MandatoryEnumeration(StrEnum):
    """
    Allowed values for Mandatory.

    Attributes:
        REQUIRED: Include elements that meet selection criteria (e.g.
            validity condition).
        OPTIONAL: Include elements that are referenced by primary
            element. E.g. TYPES OF VALUE, OPERATOR etc.
        NOT_ALLOWED: Must not be included.
    """

    REQUIRED = "required"
    OPTIONAL = "optional"
    NOT_ALLOWED = "notAllowed"
