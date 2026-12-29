from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SectionInitializationPolicyType:
    """
    SectionInitializationPolicyType describes the intended initialization
    of MemorySections.

    The following values are standardized in AUTOSAR Methodology:

    * '''INIT''': To be used for (explicitly or not explicitly) initialized
      variables.
    * '''CLEARED''': To be used for not explicitly initialized variables.
    * '''POWER-ON-CLEARED''': To be used for variables that are not
      explicitly initialized (cleared) during normal start-up. Instead
      these are cleared only after power on reset.

    Please note that the values are defined similar to the representation
    of enumeration types in the XML schema to ensure backward
    compatibility.

    :ivar value:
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
        name = "SECTION-INITIALIZATION-POLICY-TYPE"

    value: str = field()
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
