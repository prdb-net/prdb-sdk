from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_credit_role import PacanidoCredit_role

@dataclass
class PacanidoCredit(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The personId property
    person_id: Optional[str] = None
    # Allowed values: Actor.
    role: Optional[PacanidoCredit_role] = None
    # The sortOrder property
    sort_order: Optional[int] = None
    # The videoId property
    video_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoCredit:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoCredit
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoCredit()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_credit_role import PacanidoCredit_role

        from .pacanido_credit_role import PacanidoCredit_role

        fields: dict[str, Callable[[Any], None]] = {
            "personId": lambda n : setattr(self, 'person_id', n.get_str_value()),
            "role": lambda n : setattr(self, 'role', n.get_enum_value(PacanidoCredit_role)),
            "sortOrder": lambda n : setattr(self, 'sort_order', n.get_int_value()),
            "videoId": lambda n : setattr(self, 'video_id', n.get_str_value()),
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
        writer.write_str_value("personId", self.person_id)
        writer.write_enum_value("role", self.role)
        writer.write_int_value("sortOrder", self.sort_order)
        writer.write_str_value("videoId", self.video_id)
        writer.write_additional_data_value(self.additional_data)
    

