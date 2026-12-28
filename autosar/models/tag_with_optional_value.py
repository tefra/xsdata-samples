from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .integer import Integer
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TagWithOptionalValue:
    """
    A tagged value is a combination of a tag (key) and a value that gives
    supplementary information that is attached to a model element.

    Please note that keys without a value are allowed.

    :ivar key: Defines a key.
    :ivar sequence_offset: The sequenceOffset attribute supports the use
        case where TagWithOptionalValue is aggregated as splitable. If
        multiple aggregations define the same value of attribute key
        then the order in which the value collection is merged might be
        significant. As an example consider the modeling of the $PATH
        environment variable by means of a meta class
        TagWithOptionalValue. The sequenceOffset describes the relative
        position of each contribution in the concatenated value. The
        contributions are sorted in increasing integer order.
    :ivar value: Defines the corresponding value.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        AbstractServiceInstance.capabilityRecord Not Applicable for:
        Machine.environmentVariable Not Applicable for:
        ProvidedSomeipServiceInstance.capabilityRecord Not Applicable
        for: RequiredSomeipServiceInstance.capabilityRecord Not
        Applicable for: SdClientConfig.capabilityRecord Not Applicable
        for: SdServerConfig.capabilityRecord Not Applicable for:
        StartupConfig.environmentVariable Not Applicable for:
        StateDependentStartupConfig.environmentVariable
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
        name = "TAG-WITH-OPTIONAL-VALUE"

    key: String | None = field(
        default=None,
        metadata={
            "name": "KEY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sequence_offset: Integer | None = field(
        default=None,
        metadata={
            "name": "SEQUENCE-OFFSET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    value: String | None = field(
        default=None,
        metadata={
            "name": "VALUE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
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
