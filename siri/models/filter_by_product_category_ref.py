from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FilterByProductCategoryRef:
    """
    Whether results can be filtered by PRODUCT CATEGORY.

    Default is 'true'. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: bool = field(default=True)
