from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_gmltype import AbstractGmltype
from aixm.models.identifier import Identifier

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DefinitionBaseType(AbstractGmltype):
    identifier: Identifier = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
            "id": True,
        }
    )
