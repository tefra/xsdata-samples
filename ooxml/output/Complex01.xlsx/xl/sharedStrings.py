from ooxml.models.ct_rst import CtRst
from ooxml.models.sst import Sst


obj = Sst(
    si=[
        CtRst(
            t='Formatted Text'
        ),
        CtRst(
            t='Now is the time for all good men to come to the aid of their country.'
        ),
        CtRst(
            t='Second sheet'
        ),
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
            t='www.ericwhite.com'
        ),
    ],
    count=7,
    unique_count=7
)
