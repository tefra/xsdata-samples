from __future__ import annotations

from dataclasses import dataclass

from ihe.models.object_ref_type import ObjectRefType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ObjectRef(ObjectRefType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
