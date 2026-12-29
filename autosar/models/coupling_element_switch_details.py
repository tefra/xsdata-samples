from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .short_name_fragment import ShortNameFragment
from .switch_asynchronous_traffic_shaper_group_entry import (
    SwitchAsynchronousTrafficShaperGroupEntry,
)
from .switch_ats_instance_entry import SwitchAtsInstanceEntry
from .switch_flow_metering_entry import SwitchFlowMeteringEntry
from .switch_stream_filter_entry import SwitchStreamFilterEntry
from .switch_stream_gate_entry import SwitchStreamGateEntry
from .switch_stream_identification import SwitchStreamIdentification

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CouplingElementSwitchDetails:
    """
    Collection of specific details for the CouplingElement of couplingType
    switch.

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
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        CouplingElement.couplingElementDetails
    :ivar ats_instance_entrys: Collection of ATS Instance Entries.
    :ivar flow_meterings: Collection of Flow Metering Entries.
    :ivar stream_filters: Collection of Stream Filter Entries.
    :ivar stream_gates: Collection of Stream Gate Entries.
    :ivar switch_stream_identifications: Collection of switch stream
        identification entries.
    :ivar traffic_shaper_groups: Collection of Traffic Shaper Groups.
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
        name = "COUPLING-ELEMENT-SWITCH-DETAILS"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        CouplingElementSwitchDetails.ShortNameFragments | None
    ) = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-FRAGMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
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
    annotations: CouplingElementSwitchDetails.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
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
    ats_instance_entrys: (
        CouplingElementSwitchDetails.AtsInstanceEntrys | None
    ) = field(
        default=None,
        metadata={
            "name": "ATS-INSTANCE-ENTRYS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    flow_meterings: CouplingElementSwitchDetails.FlowMeterings | None = field(
        default=None,
        metadata={
            "name": "FLOW-METERINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    stream_filters: CouplingElementSwitchDetails.StreamFilters | None = field(
        default=None,
        metadata={
            "name": "STREAM-FILTERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    stream_gates: CouplingElementSwitchDetails.StreamGates | None = field(
        default=None,
        metadata={
            "name": "STREAM-GATES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    switch_stream_identifications: (
        CouplingElementSwitchDetails.SwitchStreamIdentifications | None
    ) = field(
        default=None,
        metadata={
            "name": "SWITCH-STREAM-IDENTIFICATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    traffic_shaper_groups: (
        CouplingElementSwitchDetails.TrafficShaperGroups | None
    ) = field(
        default=None,
        metadata={
            "name": "TRAFFIC-SHAPER-GROUPS",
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
    class AtsInstanceEntrys:
        switch_ats_instance_entry: list[SwitchAtsInstanceEntry] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-ATS-INSTANCE-ENTRY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class FlowMeterings:
        switch_flow_metering_entry: list[SwitchFlowMeteringEntry] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-FLOW-METERING-ENTRY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class StreamFilters:
        switch_stream_filter_entry: list[SwitchStreamFilterEntry] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-STREAM-FILTER-ENTRY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class StreamGates:
        switch_stream_gate_entry: list[SwitchStreamGateEntry] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-STREAM-GATE-ENTRY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SwitchStreamIdentifications:
        switch_stream_identification: list[SwitchStreamIdentification] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-STREAM-IDENTIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TrafficShaperGroups:
        switch_asynchronous_traffic_shaper_group_entry: list[
            SwitchAsynchronousTrafficShaperGroupEntry
        ] = field(
            default_factory=list,
            metadata={
                "name": "SWITCH-ASYNCHRONOUS-TRAFFIC-SHAPER-GROUP-ENTRY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
