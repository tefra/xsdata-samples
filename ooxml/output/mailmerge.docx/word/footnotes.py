from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_ftn_edn import CtFtnEdn
from ooxml.models.ct_p import CtP
from ooxml.models.footnotes import Footnotes
from ooxml.models.st_ftn_edn import StFtnEdn


obj = Footnotes(
    footnote=[
        CtFtnEdn(
            choice=[
                CtP(
                    choice=[
                        CtR2(
                            choice=[
                                CtR2.Separator(

                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00\xed\x13\t',
                    rsid_p=b'\x00\xed\x13\t',
                    rsid_rdefault=b'\x00\xed\x13\t'
                ),
            ],
            type_value=StFtnEdn.SEPARATOR,
            id=-1
        ),
        CtFtnEdn(
            choice=[
                CtP(
                    choice=[
                        CtR2(
                            choice=[
                                CtR2.ContinuationSeparator(

                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00\xed\x13\t',
                    rsid_p=b'\x00\xed\x13\t',
                    rsid_rdefault=b'\x00\xed\x13\t'
                ),
            ],
            type_value=StFtnEdn.CONTINUATION_SEPARATOR,
            id=0
        ),
    ]
)
