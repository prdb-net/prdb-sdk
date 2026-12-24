from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_capabilities_authentication import PacanidoCapabilities_authentication
    from .pacanido_capabilities_filters import PacanidoCapabilities_filters
    from .pacanido_capabilities_profile_revisions import PacanidoCapabilities_profileRevisions

@dataclass
class PacanidoCapabilities(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The apiVersion property
    api_version: Optional[str] = None
    # Allowed values: bearer.
    authentication: Optional[PacanidoCapabilities_authentication] = None
    # The capabilities property
    capabilities: Optional[list[str]] = None
    # The collections property
    collections: Optional[list[str]] = None
    # The filters property
    filters: Optional[PacanidoCapabilities_filters] = None
    # The hashAlgorithms property
    hash_algorithms: Optional[list[str]] = None
    # The maxBatchSize property
    max_batch_size: Optional[int] = None
    # The name property
    name: Optional[str] = None
    # The profileRevisions property
    profile_revisions: Optional[PacanidoCapabilities_profileRevisions] = None
    # The profiles property
    profiles: Optional[list[str]] = None
    # The syncCollections property
    sync_collections: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoCapabilities:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoCapabilities
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoCapabilities()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_capabilities_authentication import PacanidoCapabilities_authentication
        from .pacanido_capabilities_filters import PacanidoCapabilities_filters
        from .pacanido_capabilities_profile_revisions import PacanidoCapabilities_profileRevisions

        from .pacanido_capabilities_authentication import PacanidoCapabilities_authentication
        from .pacanido_capabilities_filters import PacanidoCapabilities_filters
        from .pacanido_capabilities_profile_revisions import PacanidoCapabilities_profileRevisions

        fields: dict[str, Callable[[Any], None]] = {
            "apiVersion": lambda n : setattr(self, 'api_version', n.get_str_value()),
            "authentication": lambda n : setattr(self, 'authentication', n.get_enum_value(PacanidoCapabilities_authentication)),
            "capabilities": lambda n : setattr(self, 'capabilities', n.get_collection_of_primitive_values(str)),
            "collections": lambda n : setattr(self, 'collections', n.get_collection_of_primitive_values(str)),
            "filters": lambda n : setattr(self, 'filters', n.get_object_value(PacanidoCapabilities_filters)),
            "hashAlgorithms": lambda n : setattr(self, 'hash_algorithms', n.get_collection_of_primitive_values(str)),
            "maxBatchSize": lambda n : setattr(self, 'max_batch_size', n.get_int_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "profileRevisions": lambda n : setattr(self, 'profile_revisions', n.get_object_value(PacanidoCapabilities_profileRevisions)),
            "profiles": lambda n : setattr(self, 'profiles', n.get_collection_of_primitive_values(str)),
            "syncCollections": lambda n : setattr(self, 'sync_collections', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("apiVersion", self.api_version)
        writer.write_enum_value("authentication", self.authentication)
        writer.write_collection_of_primitive_values("capabilities", self.capabilities)
        writer.write_collection_of_primitive_values("collections", self.collections)
        writer.write_object_value("filters", self.filters)
        writer.write_collection_of_primitive_values("hashAlgorithms", self.hash_algorithms)
        writer.write_int_value("maxBatchSize", self.max_batch_size)
        writer.write_str_value("name", self.name)
        writer.write_object_value("profileRevisions", self.profile_revisions)
        writer.write_collection_of_primitive_values("profiles", self.profiles)
        writer.write_collection_of_primitive_values("syncCollections", self.sync_collections)
        writer.write_additional_data_value(self.additional_data)
    

