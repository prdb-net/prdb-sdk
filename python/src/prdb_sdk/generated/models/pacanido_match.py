from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_document import PacanidoDocument
    from .pacanido_match_confidence import PacanidoMatch_confidence

@dataclass
class PacanidoMatch(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Allowed values: exact.
    confidence: Optional[PacanidoMatch_confidence] = None
    # The document property
    document: Optional[PacanidoDocument] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoMatch:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoMatch
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoMatch()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_document import PacanidoDocument
        from .pacanido_match_confidence import PacanidoMatch_confidence

        from .pacanido_document import PacanidoDocument
        from .pacanido_match_confidence import PacanidoMatch_confidence

        fields: dict[str, Callable[[Any], None]] = {
            "confidence": lambda n : setattr(self, 'confidence', n.get_enum_value(PacanidoMatch_confidence)),
            "document": lambda n : setattr(self, 'document', n.get_object_value(PacanidoDocument)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_enum_value("confidence", self.confidence)
        writer.write_object_value("document", self.document)
        writer.write_additional_data_value(self.additional_data)
    

