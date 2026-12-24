from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:shared:2009"


class LicenseEnum(StrEnum):
    COPYRIGHTED = "COPYRIGHTED"
    PUBLIC_DOMAIN = "PUBLIC_DOMAIN"
    CC_BY = "CC_BY"
    CC_BY_SA = "CC_BY_SA"
    CC_BY_ND = "CC_BY_ND"
    CC_BY_NC = "CC_BY_NC"
    CC_BY_NC_SA = "CC_BY_NC_SA"
    CC_BY_NC_ND = "CC_BY_NC_ND"
    USA_GOV = "USA_GOV"
    CC_MARK = "CC_MARK"
