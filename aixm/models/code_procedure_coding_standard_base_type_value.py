from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeProcedureCodingStandardBaseTypeValue(StrEnum):
    PANS_OPS = "PANS_OPS"
    ARINC_424_15 = "ARINC_424_15"
    ARINC_424_18 = "ARINC_424_18"
    ARINC_424_19 = "ARINC_424_19"
