from __future__ import annotations

from dataclasses import dataclass

from aixm.models.result_type import ResultType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ResultOf(ResultType):
    class Meta:
        name = "resultOf"
        namespace = "http://www.opengis.net/gml/3.2"
