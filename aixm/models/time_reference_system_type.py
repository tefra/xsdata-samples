from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.definition_type import DefinitionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeReferenceSystemType(DefinitionType):
    domain_of_validity: str = field(
        metadata={
            "name": "domainOfValidity",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
