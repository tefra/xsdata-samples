from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .pdu_triggering_subtypes_enum import PduTriggeringSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsCpServiceInstanceOperation:
    """
    This element represents an operation as part of the Provided Service
    Instance.

    :ivar dds_operation_request_triggering_ref: Reference to the
        PduTriggering used for the upper layer transport of this
        DdsOperation request message.
    :ivar dds_operation_response_triggering_ref: Reference to the
        PduTriggering used for the upper layer transport of this
        DdsOperation response message.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        DdsCpConsumedServiceInstance.consumedDdsOperation Applicable
        for: DdsCpProvidedServiceInstance.providedDdsOperation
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
        name = "DDS-CP-SERVICE-INSTANCE-OPERATION"

    dds_operation_request_triggering_ref: (
        DdsCpServiceInstanceOperation.DdsOperationRequestTriggeringRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-OPERATION-REQUEST-TRIGGERING-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_operation_response_triggering_ref: (
        DdsCpServiceInstanceOperation.DdsOperationResponseTriggeringRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-OPERATION-RESPONSE-TRIGGERING-REF",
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

    @dataclass(kw_only=True)
    class DdsOperationRequestTriggeringRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsOperationResponseTriggeringRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
