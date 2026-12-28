from __future__ import annotations

from dataclasses import dataclass, field

from .software_cluster_diagnostic_address_semantics_enum import (
    SoftwareClusterDiagnosticAddressSemanticsEnum,
)
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SoftwareClusterSovdAddress:
    """
    This meta-class represents the ability to define a diagnostic address
    specifically for the SOVD case.

    :ivar address_semantics: This attribute clarifies whether the
        address value shall be interpreted as a physical or a functional
        address.
    :ivar component_qualifier: This attribute is used to specify the
        component qualifier for the usage in an SOVD query.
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
        name = "SOFTWARE-CLUSTER-SOVD-ADDRESS"

    address_semantics: SoftwareClusterDiagnosticAddressSemanticsEnum | None = (
        field(
            default=None,
            metadata={
                "name": "ADDRESS-SEMANTICS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    component_qualifier: String | None = field(
        default=None,
        metadata={
            "name": "COMPONENT-QUALIFIER",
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
