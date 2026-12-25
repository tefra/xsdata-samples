from netex.models.branding import Branding
from netex.models.multilingual_string import MultilingualString


obj = Branding(
    id='Ruter',
    version='any',
    name=MultilingualString(
        content=[
            'Ruter AS',
        ]
    ),
    description=MultilingualString(
        content=[
            'Operator that runs public transport in Oslo region',
        ]
    ),
    image='http://url.to.ruter.logo/',
    url='http://ruter.no/'
)
