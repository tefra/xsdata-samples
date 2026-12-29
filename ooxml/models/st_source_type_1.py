from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


class StSourceType1(StrEnum):
    ARTICLE_IN_APERIODICAL = "ArticleInAPeriodical"
    BOOK = "Book"
    BOOK_SECTION = "BookSection"
    JOURNAL_ARTICLE = "JournalArticle"
    CONFERENCE_PROCEEDINGS = "ConferenceProceedings"
    REPORT = "Report"
    SOUND_RECORDING = "SoundRecording"
    PERFORMANCE = "Performance"
    ART = "Art"
    DOCUMENT_FROM_INTERNET_SITE = "DocumentFromInternetSite"
    INTERNET_SITE = "InternetSite"
    FILM = "Film"
    INTERVIEW = "Interview"
    PATENT = "Patent"
    ELECTRONIC_SOURCE = "ElectronicSource"
    CASE = "Case"
    MISC = "Misc"
