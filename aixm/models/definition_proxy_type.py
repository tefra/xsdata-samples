from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.definition_ref import DefinitionRef
from aixm.models.definition_type import DefinitionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DefinitionProxyType(DefinitionType):
    definition_ref: DefinitionRef = field(
        metadata={
            "name": "definitionRef",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
