from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DoiBatchId:
    """
    Publisher generated ID that uniquely identifies the DOI submission
    batch.
    """

    class Meta:
        name = "doi_batch_id"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 4,
            "max_length": 100,
        }
    )
