from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeApprovalBaseTypeValue(StrEnum):
    APPROVED = "APPROVED"
    DISAPPROVED = "DISAPPROVED"
    NOT_AUTHORISED = "NOT_AUTHORISED"
    RESTRICTED = "RESTRICTED"
