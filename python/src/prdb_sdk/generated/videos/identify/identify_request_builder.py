from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ...models.identify_videos_request import IdentifyVideosRequest
    from ...models.identify_videos_response import IdentifyVideosResponse
    from ...models.problem_details import ProblemDetails
    from .suggestions.suggestions_request_builder import SuggestionsRequestBuilder
    from .validate.validate_request_builder import ValidateRequestBuilder

class IdentifyRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /videos/identify
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new IdentifyRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/videos/identify", path_parameters)
    
    async def post(self,body: IdentifyVideosRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[IdentifyVideosResponse]:
        """
        Identifies up to 200 local files in one request and returns one result per file, mapped back by the client-assigned ref and in input order. Each file walks an identification ladder and the first rung that matches wins: MD5, OS hash, perceptual hash (compared for equality), a stored file name, the file name without its extension as a scene release title, and finally the site read out of the file name, together with the release date and the title words or actor names the name carries. A name is a strong match when site and release date are the video's and at least two significant title words agree (all of them when the title has fewer), or the full name of a credited actor who is on no other video of that site and day; weaker agreement is probable. A pHash must be computed exactly as described under Perceptual hashes in the API description; a value from any other procedure skips that rung silently rather than failing, so send none if in doubt. matchedBy names the rung and confidence says how far the result can be trusted, so a client can decide which files it may file automatically and which it must show to a person. When a rung matches several videos equally well, the server does not guess: videoId is null, confidence is ambiguous and every candidate is listed. A file that matches nothing is a result with confidence none, not an error. Set includeVideoDetails to receive the full video document per matched file; it is off by default because 200 full documents is a large response. Opt in with includeFreshness=true to receive opaque expiring freshnessToken handles for later /videos/identify/validate calls, bound to the account and complete input tuple. Proofs cover Identification including negative and Site-only answers, not Video detail freshness; changing evidence or the matching algorithm invalidates them. A proof may be absent when concurrent changes prevent validation. The whole request counts as one request against the rate limit. Full filenames and hashes are not stored. Opt-in freshness stores only an expiring tuple digest and private dependency revisions. Requires API key authentication.
        param body: Request body for identifying local files against the prdb catalogue.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[IdentifyVideosResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ...models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ProblemDetails,
            "401": ProblemDetails,
            "403": ProblemDetails,
            "429": ProblemDetails,
            "503": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.identify_videos_response import IdentifyVideosResponse

        return await self.request_adapter.send_async(request_info, IdentifyVideosResponse, error_mapping)
    
    def to_post_request_information(self,body: IdentifyVideosRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Identifies up to 200 local files in one request and returns one result per file, mapped back by the client-assigned ref and in input order. Each file walks an identification ladder and the first rung that matches wins: MD5, OS hash, perceptual hash (compared for equality), a stored file name, the file name without its extension as a scene release title, and finally the site read out of the file name, together with the release date and the title words or actor names the name carries. A name is a strong match when site and release date are the video's and at least two significant title words agree (all of them when the title has fewer), or the full name of a credited actor who is on no other video of that site and day; weaker agreement is probable. A pHash must be computed exactly as described under Perceptual hashes in the API description; a value from any other procedure skips that rung silently rather than failing, so send none if in doubt. matchedBy names the rung and confidence says how far the result can be trusted, so a client can decide which files it may file automatically and which it must show to a person. When a rung matches several videos equally well, the server does not guess: videoId is null, confidence is ambiguous and every candidate is listed. A file that matches nothing is a result with confidence none, not an error. Set includeVideoDetails to receive the full video document per matched file; it is off by default because 200 full documents is a large response. Opt in with includeFreshness=true to receive opaque expiring freshnessToken handles for later /videos/identify/validate calls, bound to the account and complete input tuple. Proofs cover Identification including negative and Site-only answers, not Video detail freshness; changing evidence or the matching algorithm invalidates them. A proof may be absent when concurrent changes prevent validation. The whole request counts as one request against the rate limit. Full filenames and hashes are not stored. Opt-in freshness stores only an expiring tuple digest and private dependency revisions. Requires API key authentication.
        param body: Request body for identifying local files against the prdb catalogue.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> IdentifyRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: IdentifyRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return IdentifyRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def suggestions(self) -> SuggestionsRequestBuilder:
        """
        The suggestions property
        """
        from .suggestions.suggestions_request_builder import SuggestionsRequestBuilder

        return SuggestionsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def validate(self) -> ValidateRequestBuilder:
        """
        The validate property
        """
        from .validate.validate_request_builder import ValidateRequestBuilder

        return ValidateRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class IdentifyRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

