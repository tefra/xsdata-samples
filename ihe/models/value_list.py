from __future__ import annotations

from dataclasses import dataclass

from ihe.models.value_list_type import ValueListType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ValueList(ValueListType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
