from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


class ResponseOptionTypeReturnType(StrEnum):
    OBJECT_REF = "ObjectRef"
    REGISTRY_OBJECT = "RegistryObject"
    LEAF_CLASS = "LeafClass"
    LEAF_CLASS_WITH_REPOSITORY_ITEM = "LeafClassWithRepositoryItem"
