from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_solid_type import AbstractSolidType
from aixm.models.shell_property_type import ShellPropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SolidType(AbstractSolidType):
    exterior: ShellPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    interior: list[ShellPropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
