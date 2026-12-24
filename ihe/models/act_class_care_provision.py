from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassCareProvision(StrEnum):
    """
    specDomain: S18964 (C-0-T11527-S13856-S18964-cpt).
    """

    PCPR = "PCPR"
    ENC = "ENC"
