from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ci_telephone_type import CiTelephoneType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class CiTelephone(CiTelephoneType):
    class Meta:
        name = "CI_Telephone"
        namespace = "http://www.isotc211.org/2005/gmd"
