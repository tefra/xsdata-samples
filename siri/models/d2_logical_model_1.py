from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.exchange import Exchange
from siri.models.extension_type import ExtensionType
from siri.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class D2LogicalModel1:
    class Meta:
        name = "D2LogicalModel"

    exchange: Exchange = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    payload_publication: PayloadPublication | None = field(
        default=None,
        metadata={
            "name": "payloadPublication",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    d2_logical_model_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "d2LogicalModelExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    model_base_version: str = field(
        init=False,
        default="2.0RC1",
        metadata={
            "name": "modelBaseVersion",
            "type": "Attribute",
            "required": True,
        },
    )
