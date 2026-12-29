from ooxml.models.ct_rst import CtRst
from ooxml.models.sst import Sst


obj = Sst(
    si=[
        CtRst(
            t='a'
        ),
        CtRst(
            t='b'
        ),
        CtRst(
            t='c'
        ),
        CtRst(
            t='second sheet'
        ),
    ],
    count=4,
    unique_count=4
)
