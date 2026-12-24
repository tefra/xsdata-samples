from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassOntological(StrEnum):
    """
    abstDomain: A10428 (C-0-T11555-S13940-A10428-cpt).
    """

    GEN = "GEN"
    GRIC = "GRIC"
    EQUIV = "EQUIV"
    SAME = "SAME"
    SUBY = "SUBY"
    INST = "INST"
    SUBS = "SUBS"
