from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .pacanido_credit import PacanidoCredit
    from .pacanido_document_schema_version import PacanidoDocument_schemaVersion
    from .pacanido_person import PacanidoPerson
    from .pacanido_preview import PacanidoPreview
    from .pacanido_source import PacanidoSource
    from .pacanido_studio import PacanidoStudio
    from .pacanido_tag import PacanidoTag
    from .pacanido_version import PacanidoVersion
    from .pacanido_video import PacanidoVideo

@dataclass
class PacanidoDocument(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The associatedIds property
    associated_ids: Optional[list[str]] = None
    # The categories property
    categories: Optional[list[PacanidoTag]] = None
    # The credits property
    credits: Optional[list[PacanidoCredit]] = None
    # The people property
    people: Optional[list[PacanidoPerson]] = None
    # The previewImages property
    preview_images: Optional[list[PacanidoPreview]] = None
    # The profileId property
    profile_id: Optional[str] = None
    # The profileRevision property
    profile_revision: Optional[int] = None
    # Allowed values: 1.
    schema_version: Optional[PacanidoDocument_schemaVersion] = None
    # The sources property
    sources: Optional[list[PacanidoSource]] = None
    # The studios property
    studios: Optional[list[PacanidoStudio]] = None
    # The tags property
    tags: Optional[list[PacanidoTag]] = None
    # The versions property
    versions: Optional[list[PacanidoVersion]] = None
    # The video property
    video: Optional[PacanidoVideo] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PacanidoDocument:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PacanidoDocument
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PacanidoDocument()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pacanido_credit import PacanidoCredit
        from .pacanido_document_schema_version import PacanidoDocument_schemaVersion
        from .pacanido_person import PacanidoPerson
        from .pacanido_preview import PacanidoPreview
        from .pacanido_source import PacanidoSource
        from .pacanido_studio import PacanidoStudio
        from .pacanido_tag import PacanidoTag
        from .pacanido_version import PacanidoVersion
        from .pacanido_video import PacanidoVideo

        from .pacanido_credit import PacanidoCredit
        from .pacanido_document_schema_version import PacanidoDocument_schemaVersion
        from .pacanido_person import PacanidoPerson
        from .pacanido_preview import PacanidoPreview
        from .pacanido_source import PacanidoSource
        from .pacanido_studio import PacanidoStudio
        from .pacanido_tag import PacanidoTag
        from .pacanido_version import PacanidoVersion
        from .pacanido_video import PacanidoVideo

        fields: dict[str, Callable[[Any], None]] = {
            "associatedIds": lambda n : setattr(self, 'associated_ids', n.get_collection_of_primitive_values(str)),
            "categories": lambda n : setattr(self, 'categories', n.get_collection_of_object_values(PacanidoTag)),
            "credits": lambda n : setattr(self, 'credits', n.get_collection_of_object_values(PacanidoCredit)),
            "people": lambda n : setattr(self, 'people', n.get_collection_of_object_values(PacanidoPerson)),
            "previewImages": lambda n : setattr(self, 'preview_images', n.get_collection_of_object_values(PacanidoPreview)),
            "profileId": lambda n : setattr(self, 'profile_id', n.get_str_value()),
            "profileRevision": lambda n : setattr(self, 'profile_revision', n.get_int_value()),
            "schemaVersion": lambda n : setattr(self, 'schema_version', n.get_enum_value(PacanidoDocument_schemaVersion)),
            "sources": lambda n : setattr(self, 'sources', n.get_collection_of_object_values(PacanidoSource)),
            "studios": lambda n : setattr(self, 'studios', n.get_collection_of_object_values(PacanidoStudio)),
            "tags": lambda n : setattr(self, 'tags', n.get_collection_of_object_values(PacanidoTag)),
            "versions": lambda n : setattr(self, 'versions', n.get_collection_of_object_values(PacanidoVersion)),
            "video": lambda n : setattr(self, 'video', n.get_object_value(PacanidoVideo)),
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
        writer.write_collection_of_primitive_values("associatedIds", self.associated_ids)
        writer.write_collection_of_object_values("categories", self.categories)
        writer.write_collection_of_object_values("credits", self.credits)
        writer.write_collection_of_object_values("people", self.people)
        writer.write_collection_of_object_values("previewImages", self.preview_images)
        writer.write_str_value("profileId", self.profile_id)
        writer.write_int_value("profileRevision", self.profile_revision)
        writer.write_enum_value("schemaVersion", self.schema_version)
        writer.write_collection_of_object_values("sources", self.sources)
        writer.write_collection_of_object_values("studios", self.studios)
        writer.write_collection_of_object_values("tags", self.tags)
        writer.write_collection_of_object_values("versions", self.versions)
        writer.write_object_value("video", self.video)
        writer.write_additional_data_value(self.additional_data)
    

