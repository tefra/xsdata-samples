from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.group_link import GroupLink
from musicxml.models.instrument_link import InstrumentLink
from musicxml.models.part_link_actuate import PartLinkActuate
from musicxml.models.part_link_show import PartLinkShow
from musicxml.models.part_link_type import PartLinkType


@dataclass(kw_only=True)
class PartLink:
    class Meta:
        name = "part-link"

    actuate: PartLinkActuate = field(
        default=PartLinkActuate.ON_REQUEST,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: PartLinkShow = field(
        default=PartLinkShow.REPLACE,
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
    type_value: PartLinkType = field(
        init=False,
        default=PartLinkType.SIMPLE,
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
    instrument_link: list[InstrumentLink] = field(
        default_factory=list,
        metadata={
            "name": "instrument-link",
            "type": "Element",
        },
    )
    group_link: list[GroupLink] = field(
        default_factory=list,
        metadata={
            "name": "group-link",
            "type": "Element",
        },
    )
