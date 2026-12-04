# Copyright (c) 2026, AG2ai, Inc., AG2ai open-source projects maintainers and core contributors
#
# SPDX-License-Identifier: Apache-2.0

from typing import Any

from ag2.events import BaseEvent, Field, ProviderReplay


class BedrockReasoningEvent(BaseEvent, ProviderReplay):
    """A Converse ``reasoningContent`` block, kept for the next request.

    With reasoning on (e.g. Claude extended thinking), Converse refuses a tool loop whose
    assistant turn comes back without the reasoning block that preceded its ``toolUse``,
    and the block must come back unmodified: the text with its ``signature``, or the
    opaque ``redactedContent``. ``ModelReasoning`` carries the text for display but is
    transient, so this event is the replay anchor.
    """

    __replay_role__ = "anchor"

    text: str | None = None
    signature: str | None = Field(default=None, repr=False)
    redacted_content: bytes | None = Field(default=None, repr=False)

    def to_block(self) -> dict[str, Any]:
        """The ``reasoningContent`` content block as Converse accepts it back."""
        if self.redacted_content is not None:
            return {"reasoningContent": {"redactedContent": self.redacted_content}}
        reasoning_text: dict[str, Any] = {"text": self.text or ""}
        if self.signature is not None:
            reasoning_text["signature"] = self.signature
        return {"reasoningContent": {"reasoningText": reasoning_text}}
