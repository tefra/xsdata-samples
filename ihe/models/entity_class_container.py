from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassContainer(StrEnum):
    """
    specDomain: S11622 (C-0-T10882-S13922-S10883-S13934-S11622-cpt).
    """

    CONT = "CONT"
    HOLD = "HOLD"
