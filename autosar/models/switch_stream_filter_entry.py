from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .boolean import Boolean
from .category_string import CategoryString
from .coupling_port_asynchronous_traffic_shaper_subtypes_enum import (
    CouplingPortAsynchronousTrafficShaperSubtypesEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .switch_ats_instance_entry_subtypes_enum import (
    SwitchAtsInstanceEntrySubtypesEnum,
)
from .switch_flow_metering_entry_subtypes_enum import (
    SwitchFlowMeteringEntrySubtypesEnum,
)
from .switch_stream_gate_entry_subtypes_enum import (
    SwitchStreamGateEntrySubtypesEnum,
)
from .switch_stream_identification_subtypes_enum import (
    SwitchStreamIdentificationSubtypesEnum,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SwitchStreamFilterEntry:
    """
    Defines a Stream Filter Entry.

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
    :ivar asynchronous_traffic_shaper_ref: Reference to the Asynchronous
        Traffic Shaper (ATS).
    :ivar ats_instance_entry_ref: Reference to the ATS Instance Entry.
    :ivar filter_priority: Defines the Priority of this Stream Filter
        Entry.
    :ivar flow_metering_ref: Reference to a Flow Metering Entry.
    :ivar max_sdu_size: Defines the maximum SDU size (size of an
        Ethernet package) which is acceptable to be processed by the
        Ethernet switch.
    :ivar stream_gate_ref: Reference to a Stream Gate Entry.
    :ivar stream_identification_handle_refs: Reference to the
        SwitchStreamIdentifications this StreamFilterEntry applies to.
    :ivar stream_identification_wildcard: Defines whether this Stream
        Filter Entry includes the wildcard for
        SwitchStreamIdentification.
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
        name = "SWITCH-STREAM-FILTER-ENTRY"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: SwitchStreamFilterEntry.ShortNameFragments | None = (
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
    annotations: SwitchStreamFilterEntry.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    asynchronous_traffic_shaper_ref: (
        SwitchStreamFilterEntry.AsynchronousTrafficShaperRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ASYNCHRONOUS-TRAFFIC-SHAPER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ats_instance_entry_ref: (
        SwitchStreamFilterEntry.AtsInstanceEntryRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ATS-INSTANCE-ENTRY-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    filter_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "FILTER-PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    flow_metering_ref: SwitchStreamFilterEntry.FlowMeteringRef | None = field(
        default=None,
        metadata={
            "name": "FLOW-METERING-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_sdu_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SDU-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    stream_gate_ref: SwitchStreamFilterEntry.StreamGateRef | None = field(
        default=None,
        metadata={
            "name": "STREAM-GATE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    stream_identification_handle_refs: (
        SwitchStreamFilterEntry.StreamIdentificationHandleRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "STREAM-IDENTIFICATION-HANDLE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    stream_identification_wildcard: Boolean | None = field(
        default=None,
        metadata={
            "name": "STREAM-IDENTIFICATION-WILDCARD",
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
    class AsynchronousTrafficShaperRef(Ref):
        dest: CouplingPortAsynchronousTrafficShaperSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class AtsInstanceEntryRef(Ref):
        dest: SwitchAtsInstanceEntrySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class FlowMeteringRef(Ref):
        dest: SwitchFlowMeteringEntrySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class StreamGateRef(Ref):
        dest: SwitchStreamGateEntrySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class StreamIdentificationHandleRefs:
        stream_identification_handle_ref: list[
            SwitchStreamFilterEntry.StreamIdentificationHandleRefs.StreamIdentificationHandleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "STREAM-IDENTIFICATION-HANDLE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class StreamIdentificationHandleRef(Ref):
            dest: SwitchStreamIdentificationSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
