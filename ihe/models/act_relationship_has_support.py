from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipHasSupport(StrEnum):
    """
    specDomain: S10330 (C-0-T10317-S10329-S10330-cpt).
    """

    SPRT = "SPRT"
    SPRTBND = "SPRTBND"
