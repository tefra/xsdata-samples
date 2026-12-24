from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassOrganization(StrEnum):
    """
    specDomain: S10889 (C-0-T10882-S13922-S10889-cpt).
    """

    STATE = "STATE"
    NAT = "NAT"
    ORG = "ORG"
    PUB = "PUB"
