from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityDeterminerDetermined(StrEnum):
    """
    specDomain: S10879 (C-0-T10878-S10879-cpt).
    """

    KIND = "KIND"
    QUANTIFIED_KIND = "QUANTIFIED_KIND"
