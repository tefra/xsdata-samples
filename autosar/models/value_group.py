from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .multilanguage_long_name import MultilanguageLongName
from .numerical_or_text import NumericalOrText
from .numerical_value import NumericalValue
from .numerical_value_variation_point import NumericalValueVariationPoint
from .verbatim_string import VerbatimString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ValueGroup:
    """
    This element enables values to be grouped.

    It can be used to perform row and column-orientated groupings, so that
    these can be rendered properly e.g. as a table.

    :ivar label: This label allows to give the valueGroup a particular
        name. It can be used if the Values are rendered as a table.
    :ivar choice:
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "VALUE-GROUP"

    label: MultilanguageLongName | None = field(
        default=None,
        metadata={
            "name": "LABEL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    choice: list[
        NumericalOrText
        | NumericalValueVariationPoint
        | VerbatimString
        | NumericalValue
        | ValueGroup
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VTF",
                    "type": NumericalOrText,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VF",
                    "type": NumericalValueVariationPoint,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VT",
                    "type": VerbatimString,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "V",
                    "type": NumericalValue,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VG",
                    "type": ForwardRef("ValueGroup"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )
