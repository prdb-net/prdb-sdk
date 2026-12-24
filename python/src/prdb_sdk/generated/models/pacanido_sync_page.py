from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_sync_page_mode import PacanidoSyncPage_mode

@dataclass
class PacanidoSyncPage(AdditionalDataHolder, Parsable):
    """
    Complete replacements and removed IDs. hashIndex contains only ID and versions.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The checkpoint property
    checkpoint: Optional[str] = None
    # The deleted property
    deleted: Optional[list[str]] = None
    # Allowed values: snapshot, changes.
    mode: Optional[PacanidoSyncPage_mode] = None
    # The nextCursor property
    next_cursor: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoSyncPage:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoSyncPage
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoSyncPage()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_sync_page_mode import PacanidoSyncPage_mode

        from .pacanido_sync_page_mode import PacanidoSyncPage_mode

        fields: dict[str, Callable[[Any], None]] = {
            "checkpoint": lambda n : setattr(self, 'checkpoint', n.get_str_value()),
            "deleted": lambda n : setattr(self, 'deleted', n.get_collection_of_primitive_values(str)),
            "mode": lambda n : setattr(self, 'mode', n.get_enum_value(PacanidoSyncPage_mode)),
            "nextCursor": lambda n : setattr(self, 'next_cursor', n.get_str_value()),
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
        writer.write_str_value("checkpoint", self.checkpoint)
        writer.write_collection_of_primitive_values("deleted", self.deleted)
        writer.write_enum_value("mode", self.mode)
        writer.write_str_value("nextCursor", self.next_cursor)
        writer.write_additional_data_value(self.additional_data)
    

