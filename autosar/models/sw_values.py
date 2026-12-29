from __future__ import annotations

from dataclasses import dataclass, field

from .numerical_or_text import NumericalOrText
from .numerical_value import NumericalValue
from .numerical_value_variation_point import NumericalValueVariationPoint
from .value_group import ValueGroup
from .verbatim_string import VerbatimString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SwValues:
    """
    This meta-class represents a list of values.

    These values can either be the input values of a curve (abscissa
    values) or the associated values (ordinate values).

    For multidimensional structures, the values are ordered such that they
    follow the memory layout, see TPS_SWCT_01882

    In particular for maps and cuboids etc. the resulting long value list
    can be subsectioned using ValueGroup. But the processing needs to be
    done as if vg is not there.

    Note that numerical values and textual values should not be mixed.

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
        name = "SW-VALUES"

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
                    "type": ValueGroup,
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
