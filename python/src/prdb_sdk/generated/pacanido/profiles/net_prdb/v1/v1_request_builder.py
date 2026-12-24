from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .artwork.artwork_request_builder import ArtworkRequestBuilder
    from .capabilities.capabilities_request_builder import CapabilitiesRequestBuilder
    from .catalog.catalog_request_builder import CatalogRequestBuilder
    from .lookup.lookup_request_builder import LookupRequestBuilder
    from .search.search_request_builder import SearchRequestBuilder
    from .sync.sync_request_builder import SyncRequestBuilder
    from .video.video_request_builder import VideoRequestBuilder

class V1RequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /pacanido/profiles/net.prdb/v1
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new V1RequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/pacanido/profiles/net.prdb/v1", path_parameters)
    
    @property
    def artwork(self) -> ArtworkRequestBuilder:
        """
        The artwork property
        """
        from .artwork.artwork_request_builder import ArtworkRequestBuilder

        return ArtworkRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def capabilities(self) -> CapabilitiesRequestBuilder:
        """
        The capabilities property
        """
        from .capabilities.capabilities_request_builder import CapabilitiesRequestBuilder

        return CapabilitiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def catalog(self) -> CatalogRequestBuilder:
        """
        The catalog property
        """
        from .catalog.catalog_request_builder import CatalogRequestBuilder

        return CatalogRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def lookup(self) -> LookupRequestBuilder:
        """
        The lookup property
        """
        from .lookup.lookup_request_builder import LookupRequestBuilder

        return LookupRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def search(self) -> SearchRequestBuilder:
        """
        The search property
        """
        from .search.search_request_builder import SearchRequestBuilder

        return SearchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def sync(self) -> SyncRequestBuilder:
        """
        The sync property
        """
        from .sync.sync_request_builder import SyncRequestBuilder

        return SyncRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def video(self) -> VideoRequestBuilder:
        """
        The video property
        """
        from .video.video_request_builder import VideoRequestBuilder

        return VideoRequestBuilder(self.request_adapter, self.path_parameters)
    

