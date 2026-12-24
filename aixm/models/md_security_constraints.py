from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_security_constraints_type import MdSecurityConstraintsType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdSecurityConstraints(MdSecurityConstraintsType):
    class Meta:
        name = "MD_SecurityConstraints"
        namespace = "http://www.isotc211.org/2005/gmd"
