from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.definition_proxy import DefinitionProxy

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IndirectEntryType:
    definition_proxy: DefinitionProxy = field(
        metadata={
            "name": "DefinitionProxy",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
