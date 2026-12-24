from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassState(StrEnum):
    """
    specDomain: S10890 (C-0-T10882-S13922-S10889-S10890-cpt).
    """

    STATE = "STATE"
    NAT = "NAT"
