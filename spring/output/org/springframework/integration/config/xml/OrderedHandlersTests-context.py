from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Aggregator
from spring.models.org.springframework.schema.integration import Bridge
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Filter
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import ObjectToStringTransformer
from spring.models.org.springframework.schema.integration import PayloadDeserializingTransformer
from spring.models.org.springframework.schema.integration import PayloadSerializingTransformer
from spring.models.org.springframework.schema.integration import Resequencer
from spring.models.org.springframework.schema.integration import Router
from spring.models.org.springframework.schema.integration import ServiceActivator
from spring.models.org.springframework.schema.integration import ServiceActivatorType
from spring.models.org.springframework.schema.integration import Splitter
from spring.models.org.springframework.schema.integration import Transformer
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        Channel(
            id='channel'
        ),
        Bridge(
            input_channel='cannel',
            order='5',
            id='endpoint5'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='bar',
                    name='foo'
                ),
            ],
            id='endpoint11',
            input_channel='channel',
            order='11'
        ),
        Splitter(
            id='endpoint1',
            ref='bean',
            method='handle',
            input_channel='channel',
            order='1'
        ),
        ObjectToStringTransformer(
            id='endpoint13',
            input_channel='channel',
            order='13'
        ),
        Filter(
            id='endpoint8',
            ref='bean',
            method='filter',
            input_channel='channel',
            order='8'
        ),
        Resequencer(
            id='endpoint10',
            input_channel='channel',
            order='10'
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    ref='bean'
                ),
            ],
            input_channel='channel',
            order='6',
            id='endpoint6'
        ),
        ServiceActivator(
            id='endpoint3',
            ref='bean',
            method='handle',
            input_channel='channel',
            order='3'
        ),
        PayloadDeserializingTransformer(
            id='endpoint12',
            input_channel='channel',
            order='12'
        ),
        Aggregator(
            id='endpoint4',
            input_channel='channel',
            order='4'
        ),
        PayloadSerializingTransformer(
            id='endpoint9',
            input_channel='channel',
            order='9'
        ),
        Router(
            id='endpoint7',
            ref='bean',
            method='handle',
            input_channel='channel',
            order='7'
        ),
        Transformer(
            id='endpoint2',
            ref='bean',
            input_channel='channel',
            order='2'
        ),
        Bean(
            id='bean',
            class_value='org.springframework.integration.config.xml.OrderedHandlersTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
