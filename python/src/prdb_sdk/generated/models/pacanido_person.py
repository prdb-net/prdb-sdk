from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PacanidoPerson(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The birthDate property
    birth_date: Optional[datetime.date] = None
    # The customSocialUrl1 property
    custom_social_url1: Optional[str] = None
    # The customSocialUrl2 property
    custom_social_url2: Optional[str] = None
    # The customSocialUrl3 property
    custom_social_url3: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The portrait property
    portrait: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoPerson:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoPerson
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoPerson()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "birthDate": lambda n : setattr(self, 'birth_date', n.get_date_value()),
            "customSocialUrl1": lambda n : setattr(self, 'custom_social_url1', n.get_str_value()),
            "customSocialUrl2": lambda n : setattr(self, 'custom_social_url2', n.get_str_value()),
            "customSocialUrl3": lambda n : setattr(self, 'custom_social_url3', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "portrait": lambda n : setattr(self, 'portrait', n.get_str_value()),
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
        writer.write_date_value("birthDate", self.birth_date)
        writer.write_str_value("customSocialUrl1", self.custom_social_url1)
        writer.write_str_value("customSocialUrl2", self.custom_social_url2)
        writer.write_str_value("customSocialUrl3", self.custom_social_url3)
        writer.write_str_value("description", self.description)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("portrait", self.portrait)
        writer.write_additional_data_value(self.additional_data)
    

