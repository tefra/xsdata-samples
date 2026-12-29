from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_external_connection_type import StExternalConnectionType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTextField2:
    class Meta:
        name = "CT_TextField"

    type_value: StExternalConnectionType = field(
        default=StExternalConnectionType.GENERAL,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    position: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
