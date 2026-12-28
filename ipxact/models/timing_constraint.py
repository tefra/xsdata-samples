from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.delay_value_type import DelayValueType
from ipxact.models.edge_value_type import EdgeValueType

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class TimingConstraint:
    """
    Defines a timing constraint for the associated port.

    The constraint is relative to the clock specified by the clockName
    attribute. The clockEdge indicates which clock edge the constraint is
    associated with (default is rising edge). The delayType attribute can
    be specified to further refine the constraint.

    :ivar value:
    :ivar clock_edge: Indicates the clock edge that a timing constraint
        is relative to.
    :ivar delay_type: Indicates the type of delay in a timing constraint
        - minimum or maximum.
    :ivar clock_name: Indicates the name of the clock to which this
        constraint applies.
    :ivar id:
    """

    class Meta:
        name = "timingConstraint"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    value: float = field(
        metadata={
            "min_inclusive": 0.0,
            "max_inclusive": 100.0,
        }
    )
    clock_edge: EdgeValueType | None = field(
        default=None,
        metadata={
            "name": "clockEdge",
            "type": "Attribute",
        },
    )
    delay_type: DelayValueType | None = field(
        default=None,
        metadata={
            "name": "delayType",
            "type": "Attribute",
        },
    )
    clock_name: str = field(
        metadata={
            "name": "clockName",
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
