from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.date_t import DateT

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class PostedDate(DateT):
    """
    The date a pre-print was posted to a repository.
    """

    class Meta:
        name = "posted_date"
        namespace = "http://www.crossref.org/schema/5.5.0"
