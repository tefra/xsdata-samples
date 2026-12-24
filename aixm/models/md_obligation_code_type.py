from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


class MdObligationCodeType(StrEnum):
    MANDATORY = "mandatory"
    OPTIONAL = "optional"
    CONDITIONAL = "conditional"
