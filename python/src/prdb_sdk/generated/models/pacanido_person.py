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
    # The countryId property
    country_id: Optional[int] = None
    # The customInteger1 property
    custom_integer1: Optional[int] = None
    # The customInteger10 property
    custom_integer10: Optional[int] = None
    # The customInteger11 property
    custom_integer11: Optional[int] = None
    # The customInteger2 property
    custom_integer2: Optional[int] = None
    # The customInteger3 property
    custom_integer3: Optional[int] = None
    # The customInteger4 property
    custom_integer4: Optional[int] = None
    # The customInteger5 property
    custom_integer5: Optional[int] = None
    # The customInteger6 property
    custom_integer6: Optional[int] = None
    # The customInteger7 property
    custom_integer7: Optional[int] = None
    # The customInteger8 property
    custom_integer8: Optional[int] = None
    # The customInteger9 property
    custom_integer9: Optional[int] = None
    # The customSocialUrl1 property
    custom_social_url1: Optional[str] = None
    # The customSocialUrl2 property
    custom_social_url2: Optional[str] = None
    # The customSocialUrl3 property
    custom_social_url3: Optional[str] = None
    # The customString1 property
    custom_string1: Optional[str] = None
    # The customString2 property
    custom_string2: Optional[str] = None
    # The customString3 property
    custom_string3: Optional[str] = None
    # The customString4 property
    custom_string4: Optional[str] = None
    # The customString5 property
    custom_string5: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The externalId1 property
    external_id1: Optional[str] = None
    # The externalId2 property
    external_id2: Optional[str] = None
    # The genderId property
    gender_id: Optional[int] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The portrait property
    portrait: Optional[str] = None
    # The websiteUrl property
    website_url: Optional[str] = None
    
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
            "countryId": lambda n : setattr(self, 'country_id', n.get_int_value()),
            "customInteger1": lambda n : setattr(self, 'custom_integer1', n.get_int_value()),
            "customInteger10": lambda n : setattr(self, 'custom_integer10', n.get_int_value()),
            "customInteger11": lambda n : setattr(self, 'custom_integer11', n.get_int_value()),
            "customInteger2": lambda n : setattr(self, 'custom_integer2', n.get_int_value()),
            "customInteger3": lambda n : setattr(self, 'custom_integer3', n.get_int_value()),
            "customInteger4": lambda n : setattr(self, 'custom_integer4', n.get_int_value()),
            "customInteger5": lambda n : setattr(self, 'custom_integer5', n.get_int_value()),
            "customInteger6": lambda n : setattr(self, 'custom_integer6', n.get_int_value()),
            "customInteger7": lambda n : setattr(self, 'custom_integer7', n.get_int_value()),
            "customInteger8": lambda n : setattr(self, 'custom_integer8', n.get_int_value()),
            "customInteger9": lambda n : setattr(self, 'custom_integer9', n.get_int_value()),
            "customSocialUrl1": lambda n : setattr(self, 'custom_social_url1', n.get_str_value()),
            "customSocialUrl2": lambda n : setattr(self, 'custom_social_url2', n.get_str_value()),
            "customSocialUrl3": lambda n : setattr(self, 'custom_social_url3', n.get_str_value()),
            "customString1": lambda n : setattr(self, 'custom_string1', n.get_str_value()),
            "customString2": lambda n : setattr(self, 'custom_string2', n.get_str_value()),
            "customString3": lambda n : setattr(self, 'custom_string3', n.get_str_value()),
            "customString4": lambda n : setattr(self, 'custom_string4', n.get_str_value()),
            "customString5": lambda n : setattr(self, 'custom_string5', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "externalId1": lambda n : setattr(self, 'external_id1', n.get_str_value()),
            "externalId2": lambda n : setattr(self, 'external_id2', n.get_str_value()),
            "genderId": lambda n : setattr(self, 'gender_id', n.get_int_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "portrait": lambda n : setattr(self, 'portrait', n.get_str_value()),
            "websiteUrl": lambda n : setattr(self, 'website_url', n.get_str_value()),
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
        writer.write_int_value("countryId", self.country_id)
        writer.write_int_value("customInteger1", self.custom_integer1)
        writer.write_int_value("customInteger10", self.custom_integer10)
        writer.write_int_value("customInteger11", self.custom_integer11)
        writer.write_int_value("customInteger2", self.custom_integer2)
        writer.write_int_value("customInteger3", self.custom_integer3)
        writer.write_int_value("customInteger4", self.custom_integer4)
        writer.write_int_value("customInteger5", self.custom_integer5)
        writer.write_int_value("customInteger6", self.custom_integer6)
        writer.write_int_value("customInteger7", self.custom_integer7)
        writer.write_int_value("customInteger8", self.custom_integer8)
        writer.write_int_value("customInteger9", self.custom_integer9)
        writer.write_str_value("customSocialUrl1", self.custom_social_url1)
        writer.write_str_value("customSocialUrl2", self.custom_social_url2)
        writer.write_str_value("customSocialUrl3", self.custom_social_url3)
        writer.write_str_value("customString1", self.custom_string1)
        writer.write_str_value("customString2", self.custom_string2)
        writer.write_str_value("customString3", self.custom_string3)
        writer.write_str_value("customString4", self.custom_string4)
        writer.write_str_value("customString5", self.custom_string5)
        writer.write_str_value("description", self.description)
        writer.write_str_value("externalId1", self.external_id1)
        writer.write_str_value("externalId2", self.external_id2)
        writer.write_int_value("genderId", self.gender_id)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("portrait", self.portrait)
        writer.write_str_value("websiteUrl", self.website_url)
        writer.write_additional_data_value(self.additional_data)
    

