from __future__ import annotations

from dataclasses import dataclass

from aixm.models.code_list_value_type import CodeListValueType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdSpatialRepresentationTypeCode(CodeListValueType):
    class Meta:
        name = "MD_SpatialRepresentationTypeCode"
        namespace = "http://www.isotc211.org/2005/gmd"
