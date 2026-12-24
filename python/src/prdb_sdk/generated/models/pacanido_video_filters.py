from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PacanidoVideoFilters(Parsable):
    """
    Filter videos by release date (yyyy-MM-dd). Supply one or both inclusive bounds. Equal dates select a single day.
    """
    # The publishedFrom property
    published_from: Optional[datetime.date] = None
    # The publishedTo property
    published_to: Optional[datetime.date] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoVideoFilters:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoVideoFilters
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoVideoFilters()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "publishedFrom": lambda n : setattr(self, 'published_from', n.get_date_value()),
            "publishedTo": lambda n : setattr(self, 'published_to', n.get_date_value()),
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
        writer.write_date_value("publishedFrom", self.published_from)
        writer.write_date_value("publishedTo", self.published_to)
    

