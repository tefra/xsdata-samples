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
from .table import Table
from .traceable_table import TraceableTable

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TopicContent:
    """
    This meta-class represents the content of a topic.

    It is mainly a documentation block, but can also be a table.

    :ivar choice:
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
        name = "TOPIC-CONTENT"

    choice: list[
        MsrQueryP2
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
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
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
