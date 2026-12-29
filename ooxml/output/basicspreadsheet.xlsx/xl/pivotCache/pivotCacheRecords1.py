from ooxml.models.ct_index import CtIndex
from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_record import CtRecord
from ooxml.models.pivot_cache_records import PivotCacheRecords


obj = PivotCacheRecords(
    r=[
        CtRecord(
            choice=[
                CtNumber(
                    v=1.0
                ),
                CtIndex(
                    v=0
                ),
                CtNumber(
                    v=3.0
                ),
            ]
        ),
        CtRecord(
            choice=[
                CtNumber(
                    v=3.0
                ),
                CtIndex(
                    v=1
                ),
                CtNumber(
                    v=5.0
                ),
            ]
        ),
        CtRecord(
            choice=[
                CtNumber(
                    v=8.0
                ),
                CtIndex(
                    v=2
                ),
                CtNumber(
                    v=6.0
                ),
            ]
        ),
    ],
    count=3
)
