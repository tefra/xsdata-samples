from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_name_or_corporate_type import CtNameOrCorporateType
from ooxml.models.ct_name_type import CtNameType

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtAuthorType:
    class Meta:
        name = "CT_AuthorType"

    choice: list[
        CtAuthorType.Artist
        | CtAuthorType.Author
        | CtAuthorType.BookAuthor
        | CtAuthorType.Compiler
        | CtAuthorType.Composer
        | CtAuthorType.Conductor
        | CtAuthorType.Counsel
        | CtAuthorType.Director
        | CtAuthorType.Editor
        | CtAuthorType.Interviewee
        | CtAuthorType.Interviewer
        | CtAuthorType.Inventor
        | CtAuthorType.Performer
        | CtAuthorType.ProducerName
        | CtAuthorType.Translator
        | CtAuthorType.Writer
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Artist",
                    "type": ForwardRef("CtAuthorType.Artist"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Author",
                    "type": ForwardRef("CtAuthorType.Author"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "BookAuthor",
                    "type": ForwardRef("CtAuthorType.BookAuthor"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Compiler",
                    "type": ForwardRef("CtAuthorType.Compiler"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Composer",
                    "type": ForwardRef("CtAuthorType.Composer"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Conductor",
                    "type": ForwardRef("CtAuthorType.Conductor"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Counsel",
                    "type": ForwardRef("CtAuthorType.Counsel"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Director",
                    "type": ForwardRef("CtAuthorType.Director"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Editor",
                    "type": ForwardRef("CtAuthorType.Editor"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Interviewee",
                    "type": ForwardRef("CtAuthorType.Interviewee"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Interviewer",
                    "type": ForwardRef("CtAuthorType.Interviewer"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Inventor",
                    "type": ForwardRef("CtAuthorType.Inventor"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Performer",
                    "type": ForwardRef("CtAuthorType.Performer"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ProducerName",
                    "type": ForwardRef("CtAuthorType.ProducerName"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Translator",
                    "type": ForwardRef("CtAuthorType.Translator"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Writer",
                    "type": ForwardRef("CtAuthorType.Writer"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Artist(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Author(CtNameOrCorporateType):
        pass

    @dataclass(kw_only=True)
    class BookAuthor(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Compiler(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Composer(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Conductor(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Counsel(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Director(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Editor(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Interviewee(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Interviewer(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Inventor(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Performer(CtNameOrCorporateType):
        pass

    @dataclass(kw_only=True)
    class ProducerName(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Translator(CtNameType):
        pass

    @dataclass(kw_only=True)
    class Writer(CtNameType):
        pass
