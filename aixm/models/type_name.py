from __future__ import annotations

from dataclasses import dataclass

from aixm.models.type_name_type import TypeNameType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class TypeName(TypeNameType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
