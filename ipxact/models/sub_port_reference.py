from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.part_select import PartSelect

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class SubPortReference:
    """
    :ivar part_select:
    :ivar sub_port_ref: A subPort on the referenced structured port.
    :ivar id:
    """

    class Meta:
        name = "subPortReference"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    part_select: PartSelect | None = field(
        default=None,
        metadata={
            "name": "partSelect",
            "type": "Element",
        },
    )
    sub_port_ref: str = field(
        metadata={
            "name": "subPortRef",
            "type": "Attribute",
            "white_space": "collapse",
            "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
            "id": True,
        },
    )
