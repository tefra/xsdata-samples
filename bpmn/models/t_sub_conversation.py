from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .call_conversation import CallConversation
from .conversation import Conversation
from .conversation_node import ConversationNode
from .t_conversation_node import TConversationNode

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TSubConversation(TConversationNode):
    class Meta:
        name = "tSubConversation"

    choice: list[
        SubConversation | Conversation | CallConversation | ConversationNode
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "subConversation",
                    "type": ForwardRef("SubConversation"),
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "conversation",
                    "type": Conversation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "callConversation",
                    "type": CallConversation,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "conversationNode",
                    "type": ConversationNode,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class SubConversation(TSubConversation):
    class Meta:
        name = "subConversation"
        namespace = "http://www.omg.org/spec/BPMN/20100524/MODEL"
