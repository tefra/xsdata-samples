from __future__ import annotations

from dataclasses import dataclass

from aixm.models.member_name_type import MemberNameType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class MemberName(MemberNameType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
