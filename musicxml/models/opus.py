from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.opus_actuate import OpusActuate
from musicxml.models.opus_show import OpusShow
from musicxml.models.opus_type import OpusType


@dataclass(kw_only=True)
class Opus:
    class Meta:
        name = "opus"

    actuate: OpusActuate = field(
        default=OpusActuate.ON_REQUEST,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: OpusShow = field(
        default=OpusShow.REPLACE,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    type_value: OpusType = field(
        init=False,
        default=OpusType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        }
    )
