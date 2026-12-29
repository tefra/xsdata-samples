from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import MathAttributesDisplay
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfrac
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import Mspace
from mathml.models.org.w3.pkg_1998.math.math_ml import MspaceAttributesIndentalign
from mathml.models.org.w3.pkg_1998.math.math_ml import MspaceAttributesLinebreak


obj = Math(
    choice=[
        Mrow(
            choice=[
                Mfrac(
                    choice=[
                        Mrow(
                            choice=[
                                Mn(
                                    content=[
                                        '1',
                                    ]
                                ),
                            ]
                        ),
                        Mrow(
                            choice=[
                                Mn(
                                    content=[
                                        '2',
                                    ]
                                ),
                                Mi(
                                    content=[
                                        'x',
                                    ]
                                ),
                            ]
                        ),
                    ],
                    id='a'
                ),
                Mspace(
                    linebreak=MspaceAttributesLinebreak.NEWLINE,
                    indentalign=MspaceAttributesIndentalign.LEFT
                ),
                Mfrac(
                    choice=[
                        Mrow(
                            choice=[
                                Mn(
                                    content=[
                                        '1',
                                    ]
                                ),
                            ]
                        ),
                        Mrow(
                            choice=[
                                Mn(
                                    content=[
                                        '2',
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ],
    display=MathAttributesDisplay.BLOCK
)
