from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_acc import CtSimpleField
from ooxml.models.ct_body import CtBody
from ooxml.models.ct_columns import CtColumns
from ooxml.models.ct_doc_grid import CtDocGrid
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_p import CtP
from ooxml.models.ct_page_mar import CtPageMar
from ooxml.models.ct_page_sz import CtPageSz
from ooxml.models.ct_proof_err import CtProofErr
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_sect_pr import CtSectPr
from ooxml.models.document import Document
from ooxml.models.space_value import SpaceValue
from ooxml.models.st_doc_grid import StDocGrid
from ooxml.models.st_hint import StHint
from ooxml.models.st_proof_err import StProofErr


obj = Document(
    body=CtBody(
        choice=[
            CtP(
                choice=[
                    CtProofErr(
                        type_value=StProofErr.SPELL_START
                    ),
                    CtR2(
                        choice=[
                            CtR2.T(
                                value='J'
                            ),
                        ]
                    ),
                    CtR2(
                        r_pr=CtRpr2(
                            choice=[
                                CtFonts1(
                                    hint=StHint.EAST_ASIA
                                ),
                            ]
                        ),
                        choice=[
                            CtR2.T(
                                value='unzha'
                            ),
                        ]
                    ),
                    CtProofErr(
                        type_value=StProofErr.SPELL_END
                    ),
                    CtSimpleField(
                        choice=[
                            CtR2(
                                r_pr=CtRpr2(
                                    choice=[
                                        CtRpr2.NoProof(

                                        ),
                                    ]
                                ),
                                choice=[
                                    CtR2.T(
                                        value='«'
                                    ),
                                ],
                                rsid_r=b'\x00\xfe\x10\x06'
                            ),
                            CtR2(
                                r_pr=CtRpr2(
                                    choice=[
                                        CtFonts1(
                                            hint=StHint.EAST_ASIA
                                        ),
                                        CtRpr2.NoProof(

                                        ),
                                    ]
                                ),
                                choice=[
                                    CtR2.T(
                                        value='问候语'
                                    ),
                                ],
                                rsid_r=b'\x00\xfe\x10\x06'
                            ),
                            CtR2(
                                r_pr=CtRpr2(
                                    choice=[
                                        CtRpr2.NoProof(

                                        ),
                                    ]
                                ),
                                choice=[
                                    CtR2.T(
                                        value='»'
                                    ),
                                ],
                                rsid_r=b'\x00\xfe\x10\x06'
                            ),
                        ],
                        instr=' GREETINGLINE \\f "<<_BEFORE_ Dear >><<_TITLE0_>><< _LAST0_>>\n<<_AFTER_ ,>>" \\l 2052 \\e "Dear Sir or Madam," '
                    ),
                ],
                rsid_r=b'\x00xfe',
                rsid_rdefault=b'\x00xfe'
            ),
            CtP(
                choice=[
                    CtR2(
                        r_pr=CtRpr2(
                            choice=[
                                CtFonts1(
                                    hint=StHint.EAST_ASIA
                                ),
                            ]
                        ),
                        choice=[
                            CtR2.T(
                                value=' ',
                                space=SpaceValue.PRESERVE
                            ),
                        ]
                    ),
                    CtR2(
                        choice=[
                            CtR2.T(
                                value='H'
                            ),
                        ]
                    ),
                    CtR2(
                        r_pr=CtRpr2(
                            choice=[
                                CtFonts1(
                                    hint=StHint.EAST_ASIA
                                ),
                            ]
                        ),
                        choice=[
                            CtR2.T(
                                value='ello'
                            ),
                        ]
                    ),
                ],
                rsid_r=b'\x00xfe',
                rsid_rdefault=b'\x00xfe'
            ),
        ],
        sect_pr=CtSectPr(
            pg_sz=CtPageSz(
                w=11906,
                h=16838
            ),
            pg_mar=CtPageMar(
                top=1440,
                right=1800,
                bottom=1440,
                left=1800,
                header=851,
                footer=992,
                gutter=0
            ),
            cols=CtColumns(
                space=425
            ),
            doc_grid=CtDocGrid(
                type_value=StDocGrid.LINES,
                line_pitch=312
            ),
            rsid_r=b'\x00xfe',
            rsid_sect=b'\x00\xf7\x06\xa3'
        )
    )
)
