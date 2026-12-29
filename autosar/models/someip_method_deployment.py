from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .client_server_operation_subtypes_enum import (
    ClientServerOperationSubtypesEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue
from .transport_layer_protocol_enum import TransportLayerProtocolEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SomeipMethodDeployment:
    """
    SOME/IP configuration settings for a Method.

    :ivar short_name: This specifies an identifying shortName for the
        object. It needs to be unique within its context and is intended
        for humans but even more for technical reference.
    :ivar short_name_fragments: This specifies how the
        Referrable.shortName is composed of several shortNameFragments.
    :ivar long_name: This specifies the long name of the object. Long
        name is targeted to human readers and acts like a headline.
    :ivar desc: This represents a general but brief (one paragraph)
        description what the object in question is about. It is only one
        paragraph! Desc is intended to be collected into overview
        tables. This property helps a human reader to identify the
        object in question.

        More elaborate documentation, (in particular how the object is
        built or used) should go to "introduction".
    :ivar category: The category is a keyword that specializes the
        semantics of the Identifiable. It affects the expected existence
        of attributes and the applicability of constraints.
    :ivar admin_data: This represents the administrative data for the
        identifiable object.
    :ivar introduction: This represents more information about how the
        object in question is built or is used. Therefore it is a
        DocumentationBlock.
    :ivar annotations: Possibility to provide additional notes while
        defining a model element (e.g. the ECU Configuration Parameter
        Values). These are not intended as documentation but are mere
        design notes.
    :ivar minimum_send_interval: Minimum time between two consecutive
        transmissions of a service instance element (event, field,
        trigger or method call). Unit: seconds
    :ivar method_ref: Reference to a method that is deployed to a
        middleware transport layer.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ServiceInterfaceDeployment.methodDeployment Not Applicable for:
        SomeipFieldDeployment.get Not Applicable for:
        SomeipFieldDeployment.set Not Applicable for:
        UserDefinedFieldDeployment.get Not Applicable for:
        UserDefinedFieldDeployment.set
    :ivar burst_size_request: Specifies the number of segments for the
        Method Call that shall be transmitted in a burst ignoring
        separationTime. SeparationTime will then only be applied between
        bursts. If not configured, SeparationTime will be applied
        between all frames.
    :ivar burst_size_response: Specifies the number of segments for the
        Method Response that shall be transmitted in a burst ignoring
        separationTime. SeparationTime will then only be applied between
        bursts. If not configured, SeparationTime will be applied
        between all frames.
    :ivar maximum_segment_length_request: This attribute describes the
        length in bytes of one SOME/IP segment into which the Method
        Call Message will be divided. This length field includes 8 bytes
        for the Request ID, Protocol Version, Interface Version, Message
        Type and Return Code and 4 additional SOME/IP TP bytes.

        If this attribute is set to a value and the data length is
        larger than maximumSegmentLengthRequest then the corresponding
        SOME/IP message will be segmented into smaller parts that are
        transmitted over the network.
    :ivar maximum_segment_length_response: This attribute describes the
        length in bytes of one SOME/IP segment into which the Method
        Return Message will be divided. This length field includes 8
        bytes for the Request ID, Protocol Version, Interface Version,
        Message Type and Return Code and 4 additional SOME/IP TP bytes.

        If this attribute is set to a value and the data length is
        larger than maximumSegmentLengthResponse then the corresponding
        SOME/IP message will be segmented into smaller parts that are
        transmitted over the network.
    :ivar method_id: Unique Identifier within a ServiceInterface that
        identifies the Method in SOME/IP. This Identifier is sent as
        part of the Message ID in SOME/IP messages.
    :ivar segment_reception_timeout_time_request: Timer to monitor the
        successful reception of segments (in seconds) in SOME/IP for the
        Method Call.
    :ivar segment_reception_timeout_time_response: Timer to monitor the
        successful reception of segments (in seconds) in SOME/IP for the
        Method Response.
    :ivar separation_time_request: Sets the duration of the minimum time
        in seconds SOME/IP shall wait between the transmissions of
        segments into which the Method Call Message will be divided.
    :ivar separation_time_response: Sets the duration of the minimum
        time in seconds SOME/IP shall wait between the transmissions of
        segments into which the Method Return Message will be divided.
    :ivar transport_protocol: This attribute defines over which
        Transport Layer Protocol this method is intended to be sent.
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
    :ivar uuid: The purpose of this attribute is to provide a globally
        unique identifier for an instance of a meta-class. The values of
        this attribute should be globally unique strings prefixed by the
        type of identifier. For example, to include a DCE UUID as
        defined by The Open Group, the UUID would be preceded by "DCE:".
        The values of this attribute may be used to support merging of
        different AUTOSAR models. The form of the UUID (Universally
        Unique Identifier) is taken from a standard defined by the Open
        Group (was Open Software Foundation). This standard is widely
        used, including by Microsoft for COM (GUIDs) and by many
        companies for DCE, which is based on CORBA. The method for
        generating these 128-bit IDs is published in the standard and
        the effectiveness and uniqueness of the IDs is not in practice
        disputed. If the id namespace is omitted, DCE is assumed. An
        example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid
        attribute has no semantic meaning for an AUTOSAR model and there
        is no requirement for AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "SOMEIP-METHOD-DEPLOYMENT"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: SomeipMethodDeployment.ShortNameFragments | None = (
        field(
            default=None,
            metadata={
                "name": "SHORT-NAME-FRAGMENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    long_name: MultilanguageLongName | None = field(
        default=None,
        metadata={
            "name": "LONG-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    desc: MultiLanguageOverviewParagraph | None = field(
        default=None,
        metadata={
            "name": "DESC",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    category: CategoryString | None = field(
        default=None,
        metadata={
            "name": "CATEGORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    admin_data: AdminData | None = field(
        default=None,
        metadata={
            "name": "ADMIN-DATA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    introduction: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "INTRODUCTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    annotations: SomeipMethodDeployment.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    minimum_send_interval: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MINIMUM-SEND-INTERVAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_ref: SomeipMethodDeployment.MethodRef | None = field(
        default=None,
        metadata={
            "name": "METHOD-REF",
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
    burst_size_request: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "BURST-SIZE-REQUEST",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    burst_size_response: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "BURST-SIZE-RESPONSE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    maximum_segment_length_request: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAXIMUM-SEGMENT-LENGTH-REQUEST",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    maximum_segment_length_response: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAXIMUM-SEGMENT-LENGTH-RESPONSE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "METHOD-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    segment_reception_timeout_time_request: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SEGMENT-RECEPTION-TIMEOUT-TIME-REQUEST",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    segment_reception_timeout_time_response: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SEGMENT-RECEPTION-TIMEOUT-TIME-RESPONSE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    separation_time_request: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SEPARATION-TIME-REQUEST",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    separation_time_response: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SEPARATION-TIME-RESPONSE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transport_protocol: TransportLayerProtocolEnum | None = field(
        default=None,
        metadata={
            "name": "TRANSPORT-PROTOCOL",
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
    uuid: str | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ShortNameFragments:
        short_name_fragment: list[ShortNameFragment] = field(
            default_factory=list,
            metadata={
                "name": "SHORT-NAME-FRAGMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Annotations:
        annotation: list[Annotation] = field(
            default_factory=list,
            metadata={
                "name": "ANNOTATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class MethodRef(Ref):
        dest: ClientServerOperationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
