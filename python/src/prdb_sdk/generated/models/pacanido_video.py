from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PacanidoVideo(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The customInteger1 property
    custom_integer1: Optional[int] = None
    # The customString1 property
    custom_string1: Optional[str] = None
    # The customString2 property
    custom_string2: Optional[str] = None
    # The customString3 property
    custom_string3: Optional[str] = None
    # The customString4 property
    custom_string4: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The externalId1 property
    external_id1: Optional[str] = None
    # The externalId2 property
    external_id2: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The primaryPreviewImageId property
    primary_preview_image_id: Optional[str] = None
    # The publishedOn property
    published_on: Optional[datetime.date] = None
    # The sourceId property
    source_id: Optional[str] = None
    # The sourceUrl property
    source_url: Optional[str] = None
    # The title property
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoVideo:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoVideo
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoVideo()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "customInteger1": lambda n : setattr(self, 'custom_integer1', n.get_int_value()),
            "customString1": lambda n : setattr(self, 'custom_string1', n.get_str_value()),
            "customString2": lambda n : setattr(self, 'custom_string2', n.get_str_value()),
            "customString3": lambda n : setattr(self, 'custom_string3', n.get_str_value()),
            "customString4": lambda n : setattr(self, 'custom_string4', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "externalId1": lambda n : setattr(self, 'external_id1', n.get_str_value()),
            "externalId2": lambda n : setattr(self, 'external_id2', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "primaryPreviewImageId": lambda n : setattr(self, 'primary_preview_image_id', n.get_str_value()),
            "publishedOn": lambda n : setattr(self, 'published_on', n.get_date_value()),
            "sourceId": lambda n : setattr(self, 'source_id', n.get_str_value()),
            "sourceUrl": lambda n : setattr(self, 'source_url', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_int_value("customInteger1", self.custom_integer1)
        writer.write_str_value("customString1", self.custom_string1)
        writer.write_str_value("customString2", self.custom_string2)
        writer.write_str_value("customString3", self.custom_string3)
        writer.write_str_value("customString4", self.custom_string4)
        writer.write_str_value("description", self.description)
        writer.write_str_value("externalId1", self.external_id1)
        writer.write_str_value("externalId2", self.external_id2)
        writer.write_str_value("id", self.id)
        writer.write_str_value("primaryPreviewImageId", self.primary_preview_image_id)
        writer.write_date_value("publishedOn", self.published_on)
        writer.write_str_value("sourceId", self.source_id)
        writer.write_str_value("sourceUrl", self.source_url)
        writer.write_str_value("title", self.title)
        writer.write_additional_data_value(self.additional_data)
    

