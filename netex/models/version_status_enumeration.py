from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class VersionStatusEnumeration(StrEnum):
    """
    Allowed values for Statuses of VERSION.

    Attributes:
        DRAFT: This version is a draft: it is currently under
            construction and should not be used for operational
            purposes.
        PROPOSED: This version is comprehensive but not yet validated.
        VERSIONED: This is a finalised version frozen from further
            modifications.
        DEPRECATED: This is an old version: it should not be used for
            operational purposes any more.
        OTHER: Like draft, proposed, and deprecated, this version should
            not be used for operational purposes (for other reasons,
            however).
    """

    DRAFT = "draft"
    PROPOSED = "proposed"
    VERSIONED = "versioned"
    DEPRECATED = "deprecated"
    OTHER = "other"
