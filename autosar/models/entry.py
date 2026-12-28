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
from .align_enum_simple import AlignEnumSimple
from .string import String
from .valign_enum_simple import ValignEnumSimple

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class Entry:
    """
    This represents one particular table cell.

    :ivar bgcolor: This attribute is removed and left in for backward
        compatibility. Use bgcolor instead.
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
    :ivar align: Specifies how the cell ENTRY shall be horizontally
        aligned.  Default is "LEFT"
    :ivar bgcolor_attribute: This allows to recommend a background color
        of the entry. It is specified bases on 6 digits RGB hex-code.
    :ivar colname: Indicate the name of the column, where the entry
        should appear.
    :ivar colsep: Indicates whether a line should be displayed end of
        this entry.
    :ivar morerows: Number of additional rows. Default is "0"
    :ivar nameend: When an entry spans multiple column this is the name
        of the last column.
    :ivar namest: When an entry spans multiple column this is the name
        of the first column.
    :ivar rotate: Indicates if the cellcontent shall be rotated. Default
        is 0; 1 would rotate the contents 90 degree counterclockwise.
        This attribute is defined by OASIS.
    :ivar rowsep: Indicates whether a line should be displayed at the
        bottom end of the cell.
    :ivar spanname: Capture the name of entry merging multiple columns.
    :ivar valign: Indicates how the content of the cell shall be
        aligned. Default is inherited from row or tbody, otherwise "TOP"
    """

    class Meta:
        name = "ENTRY"

    bgcolor: String | None = field(
        default=None,
        metadata={
            "name": "BGCOLOR",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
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
    align: AlignEnumSimple | None = field(
        default=None,
        metadata={
            "name": "ALIGN",
            "type": "Attribute",
        },
    )
    bgcolor_attribute: str | None = field(
        default=None,
        metadata={
            "name": "BGCOLOR",
            "type": "Attribute",
        },
    )
    colname: str | None = field(
        default=None,
        metadata={
            "name": "COLNAME",
            "type": "Attribute",
        },
    )
    colsep: str | None = field(
        default=None,
        metadata={
            "name": "COLSEP",
            "type": "Attribute",
            "pattern": r"^(?:[0-1])$",
        },
    )
    morerows: str | None = field(
        default=None,
        metadata={
            "name": "MOREROWS",
            "type": "Attribute",
        },
    )
    nameend: str | None = field(
        default=None,
        metadata={
            "name": "NAMEEND",
            "type": "Attribute",
        },
    )
    namest: str | None = field(
        default=None,
        metadata={
            "name": "NAMEST",
            "type": "Attribute",
        },
    )
    rotate: str | None = field(
        default=None,
        metadata={
            "name": "ROTATE",
            "type": "Attribute",
        },
    )
    rowsep: str | None = field(
        default=None,
        metadata={
            "name": "ROWSEP",
            "type": "Attribute",
            "pattern": r"^(?:[0-1])$",
        },
    )
    spanname: str | None = field(
        default=None,
        metadata={
            "name": "SPANNAME",
            "type": "Attribute",
        },
    )
    valign: ValignEnumSimple | None = field(
        default=None,
        metadata={
            "name": "VALIGN",
            "type": "Attribute",
        },
    )
