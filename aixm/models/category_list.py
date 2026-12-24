from __future__ import annotations

from dataclasses import dataclass

from aixm.models.code_or_nil_reason_list_type import CodeOrNilReasonListType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CategoryList(CodeOrNilReasonListType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
