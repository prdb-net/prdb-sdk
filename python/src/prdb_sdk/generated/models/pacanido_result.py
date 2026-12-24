from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_match import PacanidoMatch
    from .pacanido_result_status import PacanidoResult_status

@dataclass
class PacanidoResult(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The id property
    id: Optional[int] = None
    # The match property
    match: Optional[PacanidoMatch] = None
    # Allowed values: match, missing, error.
    status: Optional[PacanidoResult_status] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_match import PacanidoMatch
        from .pacanido_result_status import PacanidoResult_status

        from .pacanido_match import PacanidoMatch
        from .pacanido_result_status import PacanidoResult_status

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_int_value()),
            "match": lambda n : setattr(self, 'match', n.get_object_value(PacanidoMatch)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(PacanidoResult_status)),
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
        writer.write_int_value("id", self.id)
        writer.write_object_value("match", self.match)
        writer.write_enum_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

