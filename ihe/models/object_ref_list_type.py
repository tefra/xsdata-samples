from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.object_ref import ObjectRef

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ObjectRefListType:
    object_ref: list[ObjectRef] = field(
        default_factory=list,
        metadata={
            "name": "ObjectRef",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
