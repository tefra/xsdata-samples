from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .boolean import Boolean
from .ref import Ref
from .udp_nm_cluster_subtypes_enum import UdpNmClusterSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class UdpNmClusterCoupling:
    """
    Udp attributes that are valid for each of the referenced (coupled)
    UdpNm clusters.

    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        NmConfig.nmClusterCoupling
    :ivar coupled_cluster_refs: Reference to coupled UdpNm Clusters.
    :ivar nm_bus_load_reduction_enabled: Enables busload reduction
        support
    :ivar nm_immediate_restart_enabled: Enables the asynchronous
        transmission of a CanNm PDU upon bus-communication request in
        Prepare-Bus-Sleep mode.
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
        name = "UDP-NM-CLUSTER-COUPLING"

    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    coupled_cluster_refs: UdpNmClusterCoupling.CoupledClusterRefs | None = (
        field(
            default=None,
            metadata={
                "name": "COUPLED-CLUSTER-REFS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    nm_bus_load_reduction_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "NM-BUS-LOAD-REDUCTION-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    nm_immediate_restart_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "NM-IMMEDIATE-RESTART-ENABLED",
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

    @dataclass(kw_only=True)
    class CoupledClusterRefs:
        coupled_cluster_ref: list[
            UdpNmClusterCoupling.CoupledClusterRefs.CoupledClusterRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "COUPLED-CLUSTER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class CoupledClusterRef(Ref):
            dest: UdpNmClusterSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
