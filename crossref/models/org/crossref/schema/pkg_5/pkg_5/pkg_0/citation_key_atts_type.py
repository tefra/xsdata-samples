from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class CitationKeyAttsType(StrEnum):
    BLOG = "blog"
    BLOG_POST = "blog_post"
    BOOK = "book"
    BOOK_CHAPTER = "book_chapter"
    COLLECTION = "collection"
    CONFERENCE_PAPER = "conference_paper"
    CONFERENCE_PROCEEDINGS = "conference_proceedings"
    DATASET = "dataset"
    DISSERTATION = "dissertation"
    JOURNAL = "journal"
    JOURNAL_ARTICLE = "journal_article"
    OTHER = "other"
    PATENT = "patent"
    PEER_REVIEW = "peer_review"
    POSTER = "poster"
    PREPRINT = "preprint"
    PROTOCOL = "protocol"
    REGISTERED_REPORT = "registered_report"
    REPORT = "report"
    SOFTWARE = "software"
    STANDARD = "standard"
    WEB_RESOURCE = "web_resource"
