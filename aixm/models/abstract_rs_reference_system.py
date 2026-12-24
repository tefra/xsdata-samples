from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_rs_reference_system_type import (
    AbstractRsReferenceSystemType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractRsReferenceSystem(AbstractRsReferenceSystemType):
    class Meta:
        name = "AbstractRS_ReferenceSystem"
        namespace = "http://www.isotc211.org/2005/gmd"
