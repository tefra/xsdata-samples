from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    DefList,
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
)
from .chapter import (
    Chapter,
    MsrQueryChapter,
)
from .msr_query_p_1 import MsrQueryP1
from .msr_query_topic_1 import MsrQueryTopic1
from .prms import Prms
from .table import Table
from .topic_1 import Topic1
from .traceable_table import TraceableTable

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ChapterModel:
    """
    This is the basic content model of a chapter except the Chapter title.

    This can be utilized in general chapters as well as in predefined
    chapters.

    A chapter has content on three levels:

    1. chapter content
    2. topics
    3. subchapters

    :ivar choice:
    :ivar topic_1_or_msr_query_topic_1:
    :ivar chapter_or_msr_query_chapter:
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
        name = "CHAPTER-MODEL"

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
                    "type": Chapter,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MSR-QUERY-CHAPTER",
                    "type": MsrQueryChapter,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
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
