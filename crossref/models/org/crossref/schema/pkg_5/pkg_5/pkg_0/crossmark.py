from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.crossmark_domain_exclusive import (
    CrossmarkDomainExclusive,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.crossmark_domains import (
    CrossmarkDomains,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.crossmark_policy import (
    CrossmarkPolicy,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.crossmark_version import (
    CrossmarkVersion,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.custom_metadata import (
    CustomMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.updates import (
    Updates,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Crossmark:
    """
    Container element for CrossMark data.

    Attributes:
        crossmark_version:
        crossmark_policy:
        crossmark_domains:
        crossmark_domain_exclusive: Some publishers encourage broad
            third party hosting of the publisher's content. Other
            publishers do not. And still others vary their policy
            depending on whether a particular article has been published
            under an OA policy or not. This boolean flag allows the
            publisher to indicate whether the Crossmarked content will
            only legitimately be updated on the Crossmark domain (true)
            or whether the publisher encourages updating the content on
            other sites as well (false).
        updates:
        custom_metadata:
    """

    class Meta:
        name = "crossmark"
        namespace = "http://www.crossref.org/schema/5.5.0"

    crossmark_version: CrossmarkVersion | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    crossmark_policy: CrossmarkPolicy | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    crossmark_domains: list[CrossmarkDomains] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    crossmark_domain_exclusive: CrossmarkDomainExclusive | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    updates: Updates | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    custom_metadata: CustomMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
