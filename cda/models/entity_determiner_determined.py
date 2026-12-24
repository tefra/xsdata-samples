from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityDeterminerDetermined(StrEnum):
    """
    specDomain: V10879 (C-0-D10878-V10879-cpt).
    """

    KIND = "KIND"
    QUANTIFIED_KIND = "QUANTIFIED_KIND"
