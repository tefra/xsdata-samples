from __future__ import annotations

from dataclasses import dataclass, field

from .shared_usage_enumeration import SharedUsageEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferabilityVersionStructure(UsageParameterVersionStructure):
    """
    Type for TRANSFERABILITY.

    Attributes:
        can_transfer: Whether ticket can be transferred to another.
        maximum_number_of_named_transferees: If product can be used by a
            named group , eg parents of a family, maximum number of
            named holders allowed.
        has_transfer_fee: Whether there is a fee for transferring ticket
            or travel document.
        shared_usage: Indicates the nature of the permitted sharing, if
            any, of products that can be shared, e.g. trips from a
            multi-trip carnet. +v1.1
    """

    class Meta:
        name = "Transferability_VersionStructure"

    can_transfer: bool | None = field(
        default=None,
        metadata={
            "name": "CanTransfer",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_named_transferees: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfNamedTransferees",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_transfer_fee: bool | None = field(
        default=None,
        metadata={
            "name": "HasTransferFee",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    shared_usage: SharedUsageEnumeration | None = field(
        default=None,
        metadata={
            "name": "SharedUsage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
