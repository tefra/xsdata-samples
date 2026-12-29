from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .admin_data import (
    AdminData,
    Annotation,
    DefList,
    DocumentationBlock,
    LabeledList,
    List,
    MlFigure,
    MlFormula,
    MsrQueryP2,
    MultiLanguageParagraph,
    MultiLanguageVerbatim,
    Note,
    StructuredReq,
    TraceableText,
    VariationPoint,
)
from .category_string import CategoryString
from .chapter_enum_break_simple import ChapterEnumBreakSimple
from .identifier import Identifier
from .keep_with_previous_enum_simple import KeepWithPreviousEnumSimple
from .msr_query_p_1 import MsrQueryP1
from .msr_query_props import MsrQueryProps
from .msr_query_topic_1 import MsrQueryTopic1
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .prms import Prms
from .short_name_fragment import ShortNameFragment
from .table import Table
from .topic_1 import Topic1
from .traceable_table import TraceableTable

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class Chapter:
    """
    This meta-class represents a chapter of a document.

    Chapters are the primary structuring element in documentation.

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
    :ivar choice:
    :ivar topic_1_or_msr_query_topic_1:
    :ivar chapter_or_msr_query_chapter:
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ChapterOrMsrQuery.chapter Applicable for:
        SwComponentDocumentation.chapter Applicable for:
        System.systemDocumentation Not Applicable for:
        MsrQueryResultChapter.chapter Not Applicable for:
        SwComponentDocumentation.swCalibrationNotes Not Applicable for:
        SwComponentDocumentation.swCarbDoc Not Applicable for:
        SwComponentDocumentation.swDiagnosticsNotes Not Applicable for:
        SwComponentDocumentation.swFeatureDef Not Applicable for:
        SwComponentDocumentation.swFeatureDesc Not Applicable for:
        SwComponentDocumentation.swMaintenanceNotes Not Applicable for:
        SwComponentDocumentation.swTestDesc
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
    :ivar si: This attribute allows to denote a semantic information
        which is used to identify documentation objects to be selected
        in customizable document views. It shall be defined in agreement
        between the involved parties.
    :ivar view: This attribute lists the document views in which the
        object shall appear. If it is missing, the object appears in all
        document views.
    :ivar break_value: This attributes allows to specify a forced page
        break.
    :ivar keep_with_previous: This attribute denotes the pagination
        policy. In particular it defines if the containing text block
        shall be kept together with the previous block.
    :ivar help_entry: This specifies an entry point in an online help
        system to be linked with the parent class. The syntax shall be
        defined by the applied help system respectively help system
        generator.

        Maybe it is a concatenated Identifier, but as of now we leave it
        as an arbitrary string.
    """

    class Meta:
        name = "CHAPTER"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: Chapter.ShortNameFragments | None = field(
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
    annotations: Chapter.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    choice: list[
        MsrQueryP1
        | MsrQueryP2
        | MultiLanguageParagraph
        | MultiLanguageVerbatim
        | List
        | DefList
        | LabeledList
        | MlFormula
        | MlFigure
        | Note
        | TraceableText
        | StructuredReq
        | Table
        | TraceableTable
        | Prms
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MSR-QUERY-P-1",
                    "type": MsrQueryP1,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MSR-QUERY-P-2",
                    "type": MsrQueryP2,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "P",
                    "type": MultiLanguageParagraph,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VERBATIM",
                    "type": MultiLanguageVerbatim,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "LIST",
                    "type": List,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "DEF-LIST",
                    "type": DefList,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "LABELED-LIST",
                    "type": LabeledList,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "FORMULA",
                    "type": MlFormula,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "FIGURE",
                    "type": MlFigure,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "NOTE",
                    "type": Note,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TRACE",
                    "type": TraceableText,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "STRUCTURED-REQ",
                    "type": StructuredReq,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TABLE",
                    "type": Table,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TRACEABLE-TABLE",
                    "type": TraceableTable,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "PRMS",
                    "type": Prms,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
        },
    )
    topic_1_or_msr_query_topic_1: list[Topic1 | MsrQueryTopic1] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TOPIC-1",
                    "type": Topic1,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MSR-QUERY-TOPIC-1",
                    "type": MsrQueryTopic1,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
        },
    )
    chapter_or_msr_query_chapter: list[Chapter | MsrQueryChapter] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CHAPTER",
                    "type": ForwardRef("Chapter"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MSR-QUERY-CHAPTER",
                    "type": ForwardRef("MsrQueryChapter"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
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
    uuid: str | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Attribute",
        },
    )
    si: list[str] = field(
        default_factory=list,
        metadata={
            "name": "SI",
            "type": "Attribute",
            "tokens": True,
        },
    )
    view: str | None = field(
        default=None,
        metadata={
            "name": "VIEW",
            "type": "Attribute",
            "pattern": r"^(?:(-?[a-zA-Z_]+)(( )+-?[a-zA-Z_]+)*)$",
        },
    )
    break_value: ChapterEnumBreakSimple | None = field(
        default=None,
        metadata={
            "name": "BREAK",
            "type": "Attribute",
        },
    )
    keep_with_previous: KeepWithPreviousEnumSimple | None = field(
        default=None,
        metadata={
            "name": "KEEP-WITH-PREVIOUS",
            "type": "Attribute",
        },
    )
    help_entry: str | None = field(
        default=None,
        metadata={
            "name": "HELP-ENTRY",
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
class MsrQueryResultChapter:
    """
    This metaclass represents the result of an msrquery which is a set of
    chapters.

    :ivar chapter: This is one particular chapter in the query result.
        This aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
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
        name = "MSR-QUERY-RESULT-CHAPTER"

    chapter: list[Chapter] = field(
        default_factory=list,
        metadata={
            "name": "CHAPTER",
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
class MsrQueryChapter:
    """
    This meta-class represents the ability to express a query which yields
    a set of chapters as a result.

    :ivar msr_query_props: This is argument and properties of the
        chapter query.
    :ivar msr_query_result_chapter: This represents the result of the
        query.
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
    :ivar si: This attribute allows to denote a semantic information
        which is used to identify documentation objects to be selected
        in customizable document views. It shall be defined in agreement
        between the involved parties.
    :ivar view: This attribute lists the document views in which the
        object shall appear. If it is missing, the object appears in all
        document views.
    :ivar break_value: This attributes allows to specify a forced page
        break.
    :ivar keep_with_previous: This attribute denotes the pagination
        policy. In particular it defines if the containing text block
        shall be kept together with the previous block.
    """

    class Meta:
        name = "MSR-QUERY-CHAPTER"

    msr_query_props: MsrQueryProps | None = field(
        default=None,
        metadata={
            "name": "MSR-QUERY-PROPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    msr_query_result_chapter: MsrQueryResultChapter | None = field(
        default=None,
        metadata={
            "name": "MSR-QUERY-RESULT-CHAPTER",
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
    si: list[str] = field(
        default_factory=list,
        metadata={
            "name": "SI",
            "type": "Attribute",
            "tokens": True,
        },
    )
    view: str | None = field(
        default=None,
        metadata={
            "name": "VIEW",
            "type": "Attribute",
            "pattern": r"^(?:(-?[a-zA-Z_]+)(( )+-?[a-zA-Z_]+)*)$",
        },
    )
    break_value: ChapterEnumBreakSimple | None = field(
        default=None,
        metadata={
            "name": "BREAK",
            "type": "Attribute",
        },
    )
    keep_with_previous: KeepWithPreviousEnumSimple | None = field(
        default=None,
        metadata={
            "name": "KEEP-WITH-PREVIOUS",
            "type": "Attribute",
        },
    )
