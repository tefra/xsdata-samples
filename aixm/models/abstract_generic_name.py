from __future__ import annotations

from dataclasses import dataclass

from aixm.models.code_type import CodeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class AbstractGenericName(CodeType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
