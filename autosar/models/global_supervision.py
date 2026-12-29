from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .alive_supervision import AliveSupervision
from .category_string import CategoryString
from .checkpoint_transition import CheckpointTransition
from .deadline_supervision import DeadlineSupervision
from .identifier import Identifier
from .logical_supervision import LogicalSupervision
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .no_checkpoint_supervision import NoCheckpointSupervision
from .no_supervision import NoSupervision
from .short_name_fragment import ShortNameFragment
from .supervision_mode import SupervisionMode
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class GlobalSupervision:
    """
    This element defines a collection of AliveSupervisions,
    DeadlineSupervisions, and LogicalSupervisions in order to provide an
    aggregated supervision state.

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
    :ivar alive_supervisions: Collection of AliveSupervisions in the
        context of this GlobalSupervision.
    :ivar deadline_supervisions: Collection of DeadlineSupervisions in
        the context of this GlobalSupervision.
    :ivar expired_supervision_tolerance: Defines the acceptable amount
        of time with EXPIRED supervision status before the
        GlobalSupervision is considered STOPPED.
    :ivar logical_supervisions: Collection of LogicalSupervisions in the
        context of this GlobalSupervision.
    :ivar no_checkpoint_supervisions: Definition of No Checkpoint
        Supervision.
    :ivar no_supervisions: Collection of NoSupervisions in the context
        of this GlobalSupervision.
    :ivar supervision_modes: Collection of SupervisionModes in the
        context of this GlobalSupervision.
    :ivar transitions: Collection of CheckpointTransitions in the
        context of this GlobalSupervision.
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
        name = "GLOBAL-SUPERVISION"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: GlobalSupervision.ShortNameFragments | None = field(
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
    annotations: GlobalSupervision.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    alive_supervisions: GlobalSupervision.AliveSupervisions | None = field(
        default=None,
        metadata={
            "name": "ALIVE-SUPERVISIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    deadline_supervisions: GlobalSupervision.DeadlineSupervisions | None = (
        field(
            default=None,
            metadata={
                "name": "DEADLINE-SUPERVISIONS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    expired_supervision_tolerance: TimeValue | None = field(
        default=None,
        metadata={
            "name": "EXPIRED-SUPERVISION-TOLERANCE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    logical_supervisions: GlobalSupervision.LogicalSupervisions | None = field(
        default=None,
        metadata={
            "name": "LOGICAL-SUPERVISIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    no_checkpoint_supervisions: (
        GlobalSupervision.NoCheckpointSupervisions | None
    ) = field(
        default=None,
        metadata={
            "name": "NO-CHECKPOINT-SUPERVISIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    no_supervisions: GlobalSupervision.NoSupervisions | None = field(
        default=None,
        metadata={
            "name": "NO-SUPERVISIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    supervision_modes: GlobalSupervision.SupervisionModes | None = field(
        default=None,
        metadata={
            "name": "SUPERVISION-MODES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transitions: GlobalSupervision.Transitions | None = field(
        default=None,
        metadata={
            "name": "TRANSITIONS",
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
    class AliveSupervisions:
        alive_supervision: list[AliveSupervision] = field(
            default_factory=list,
            metadata={
                "name": "ALIVE-SUPERVISION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class DeadlineSupervisions:
        deadline_supervision: list[DeadlineSupervision] = field(
            default_factory=list,
            metadata={
                "name": "DEADLINE-SUPERVISION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class LogicalSupervisions:
        logical_supervision: list[LogicalSupervision] = field(
            default_factory=list,
            metadata={
                "name": "LOGICAL-SUPERVISION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class NoCheckpointSupervisions:
        no_checkpoint_supervision: list[NoCheckpointSupervision] = field(
            default_factory=list,
            metadata={
                "name": "NO-CHECKPOINT-SUPERVISION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class NoSupervisions:
        no_supervision: list[NoSupervision] = field(
            default_factory=list,
            metadata={
                "name": "NO-SUPERVISION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SupervisionModes:
        supervision_mode: list[SupervisionMode] = field(
            default_factory=list,
            metadata={
                "name": "SUPERVISION-MODE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Transitions:
        checkpoint_transition: list[CheckpointTransition] = field(
            default_factory=list,
            metadata={
                "name": "CHECKPOINT-TRANSITION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
