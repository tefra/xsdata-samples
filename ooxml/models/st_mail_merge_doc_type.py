from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StMailMergeDocType(StrEnum):
    CATALOG = "catalog"
    ENVELOPES = "envelopes"
    MAILING_LABELS = "mailingLabels"
    FORM_LETTERS = "formLetters"
    EMAIL = "email"
    FAX = "fax"
