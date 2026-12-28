from __future__ import annotations

from dataclasses import dataclass, field

from .chapter import (
    Chapter,
    MsrQueryChapter,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ChapterOrMsrQuery:
    """
    This meta-class represents the ability to denote a particular chapter
    or a query returning a chapter.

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
        name = "CHAPTER-OR-MSR-QUERY"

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
