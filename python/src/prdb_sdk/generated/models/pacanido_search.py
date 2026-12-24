from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_search_collection import PacanidoSearch_collection
    from .pacanido_video_filters import PacanidoVideoFilters

@dataclass
class PacanidoSearch(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Allowed values: people, studios, videos, tags, categories, sources.
    collection: Optional[PacanidoSearch_collection] = None
    # The cursor property
    cursor: Optional[str] = None
    # Filter videos by release date (yyyy-MM-dd). Supply one or both inclusive bounds. Equal dates select a single day.
    filters: Optional[PacanidoVideoFilters] = None
    # The limit property
    limit: Optional[int] = None
    # The query property
    query: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoSearch:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoSearch
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoSearch()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_search_collection import PacanidoSearch_collection
        from .pacanido_video_filters import PacanidoVideoFilters

        from .pacanido_search_collection import PacanidoSearch_collection
        from .pacanido_video_filters import PacanidoVideoFilters

        fields: dict[str, Callable[[Any], None]] = {
            "collection": lambda n : setattr(self, 'collection', n.get_enum_value(PacanidoSearch_collection)),
            "cursor": lambda n : setattr(self, 'cursor', n.get_str_value()),
            "filters": lambda n : setattr(self, 'filters', n.get_object_value(PacanidoVideoFilters)),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "query": lambda n : setattr(self, 'query', n.get_str_value()),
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
        writer.write_enum_value("collection", self.collection)
        writer.write_str_value("cursor", self.cursor)
        writer.write_object_value("filters", self.filters)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("query", self.query)
        writer.write_additional_data_value(self.additional_data)
    

