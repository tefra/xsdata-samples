from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_element_type import ApronElementType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronElement(ApronElementType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
