from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassSupply(StrEnum):
    """
    specDomain: V11535 (C-0-D11527-V13856-V11535-cpt).
    """

    SPLY = "SPLY"
    DIET = "DIET"
