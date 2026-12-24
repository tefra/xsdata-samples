from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.md_obligation_code_type import MdObligationCodeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdObligationCode:
    class Meta:
        name = "MD_ObligationCode"
        namespace = "http://www.isotc211.org/2005/gmd"

    value: MdObligationCodeType = field()
