using System.Net;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json.Nodes;
using Microsoft.Kiota.Abstractions;
using Prdb.Sdk.Generated.Models;
using Xunit;

namespace Prdb.Sdk.Tests;

public class PacanidoTests
{
    private const string BaseUrl = "https://api.example.test/root";

    [Fact]
    public async Task Pacanido_UsesOneCredentialPerRouteAndPreservesWireContract()
    {
        var fixture = JsonNode.Parse(File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "pacanido.json")))!;
        byte[] image = [255, 0, 128, 254];
        using var handler = new Handler(async request =>
        {
            HttpResponseMessage Json(JsonNode? body, HttpStatusCode status = HttpStatusCode.OK) => new(status)
            {
                RequestMessage = request,
                Content = new StringContent(body!.ToJsonString(), Encoding.UTF8, "application/json"),
            };

            var path = request.RequestUri!.AbsolutePath;
            if (path == "/root/health")
            {
                Assert.Equal("test-key", Assert.Single(request.Headers.GetValues("X-Api-Key")));
                Assert.False(request.Headers.Contains("Authorization"));
                return Json(JsonNode.Parse("""{"status":"healthy"}"""));
            }
            Assert.Equal("Bearer test-key", Assert.Single(request.Headers.GetValues("Authorization")));
            Assert.False(request.Headers.Contains("X-Api-Key"));
            switch (path)
            {
                case "/root/pacanido/v1/capabilities":
                    return Json(fixture["capabilities"]);
                case "/root/pacanido/v1/lookup":
                    var body = JsonNode.Parse(await request.Content!.ReadAsStringAsync());
                    if (JsonNode.DeepEquals(body, fixture["unknown"]))
                        return Json(fixture["notFound"], HttpStatusCode.NotFound);
                    Assert.True(JsonNode.DeepEquals(body, fixture["lookup"]));
                    return Json(fixture["response"]!["results"]![0]!["match"]);
                case "/root/pacanido/v1/lookup/batch":
                    Assert.True(JsonNode.DeepEquals(
                        JsonNode.Parse(await request.Content!.ReadAsStringAsync()), fixture["batch"]));
                    return Json(fixture["response"]);
                default:
                    Assert.Equal("/root/pacanido/v1/artwork/preview-1", path);
                    return new HttpResponseMessage(HttpStatusCode.OK)
                    {
                        RequestMessage = request,
                        Content = new ByteArrayContent(image) { Headers = { ContentType = new MediaTypeHeaderValue("image/jpeg") } },
                    };
            }
        });
        var client = PrdbClientFactory.Create("test-key", BaseUrl + "/", handler);
        var api = client.Pacanido.V1;
        static void Configure(RequestConfiguration<DefaultQueryParameters> config)
        {
            config.Headers.Add("Authorization", "Bearer old");
            config.Headers.Add("X-Api-Key", "old");
        }
        var caps = await api.Capabilities.GetAsync(Configure);
        Assert.Equal(PacanidoCapabilities_authentication.Bearer, caps!.Authentication);
        Assert.Equal(50, caps.MaxBatchSize);
        var known = new PacanidoHashes { Oshash = "0123456789abcdef" };
        var unknown = new PacanidoHashes { Oshash = "aaaaaaaaaaaaaaaa" };
        var doc = (await api.Lookup.PostAsync(new PacanidoLookup { Hashes = known }))!.Document!;
        Assert.Equal(known.Oshash, Assert.Single(doc.Versions!).Hashes!.Oshash);
        Assert.Null(doc.Video!.Description);
        Assert.Null(doc.Video.PublishedOn);
        Assert.Equal("https://example.test/alex", doc.People![0].CustomSocialUrl1);
        Assert.Null(doc.People[1].Portrait);
        var error = await Assert.ThrowsAsync<ProblemDetails>(() =>
            api.Lookup.PostAsync(new PacanidoLookup { Hashes = unknown }));
        Assert.Equal(404, error.Status);
        var batch = await api.Lookup.Batch.PostAsync(new PacanidoBatchLookup
        {
            Items = [new() { Id = 0, Hashes = known }, new() { Id = 99, Hashes = unknown }],
        });
        var results = batch!.Results!;
        Assert.Equal(0, results[0].Id);
        Assert.Equal(PacanidoResult_status.Match, results[0].Status);
        Assert.Equal(PacanidoMatch_confidence.Exact, results[0].Match!.Confidence);
        Assert.Equal(99, results[1].Id);
        Assert.Equal(PacanidoResult_status.Missing, results[1].Status);
        Assert.Null(results[1].Match);
        using var stream = await api.Artwork[doc.PreviewImages![0].Path!].GetAsync();
        using var buffer = new MemoryStream();
        await stream!.CopyToAsync(buffer);
        Assert.Equal(image, buffer.ToArray());
        Assert.Equal("healthy", (await client.Health.GetAsync(Configure))!.Status);
    }

    [Fact]
    public async Task Redirects_ReselectCredentialsOnlyOnTheSameOrigin()
    {
        using var handler = new Handler(request =>
        {
            var pacanido = request.RequestUri!.AbsolutePath == "/root/pacanido/v1/capabilities";
            if (pacanido)
            {
                Assert.Equal("Bearer test-key", request.Headers.Authorization?.ToString());
            }
            else
            {
                Assert.Equal(BaseUrl + "/health", request.RequestUri.AbsoluteUri);
                Assert.Equal("test-key", Assert.Single(request.Headers.GetValues("X-Api-Key")));
                Assert.Null(request.Headers.Authorization);
            }
            return Task.FromResult(new HttpResponseMessage(HttpStatusCode.TemporaryRedirect)
            {
                RequestMessage = request,
                Headers = { Location = new Uri(pacanido ? BaseUrl + "/health" : "https://other.example.test/") },
            });
        });
        var client = PrdbClientFactory.Create("test-key", BaseUrl, handler);
        await Assert.ThrowsAsync<CrossOriginRedirectException>(() => client.Pacanido.V1.Capabilities.GetAsync());
    }

    [Fact]
    public async Task ProfileRoutes_UseTheBearerTokenAndReselectItOnRedirects()
    {
        var paths = new List<string>();
        using var handler = new Handler(request =>
        {
            var path = request.RequestUri!.AbsolutePath;
            paths.Add(path);
            if (path == "/root/health")
            {
                Assert.Equal("test-key", Assert.Single(request.Headers.GetValues("X-Api-Key")));
                Assert.Null(request.Headers.Authorization);
            }
            else
            {
                Assert.Equal("Bearer test-key", request.Headers.Authorization?.ToString());
                Assert.False(request.Headers.Contains("X-Api-Key"));
            }
            var location = path switch
            {
                "/root/health" => BaseUrl + "/pacanido/profiles/net.prdb/v1/capabilities",
                "/root/pacanido/profiles/net.prdb/v1/capabilities" => "https://other.example.test/",
                _ => null,
            };
            var response = new HttpResponseMessage(location is null ? HttpStatusCode.OK : HttpStatusCode.TemporaryRedirect)
            {
                RequestMessage = request,
                Content = new StringContent("{}", Encoding.UTF8, "application/json"),
            };
            if (location is not null)
            {
                response.Headers.Location = new Uri(location);
            }
            return Task.FromResult(response);
        });
        var client = PrdbClientFactory.Create("test-key", BaseUrl, handler);
        await client.Pacanido.Profiles.NetPrdb.V1.Search.PostAsync(new PacanidoSearch { Query = "example", Limit = 1 });
        await Assert.ThrowsAsync<CrossOriginRedirectException>(() => client.Health.GetAsync());
        Assert.Equal(
            ["/root/pacanido/profiles/net.prdb/v1/search", "/root/health", "/root/pacanido/profiles/net.prdb/v1/capabilities"],
            paths);
    }

    [Theory]
    [InlineData(BaseUrl + "/pacanido/v10/?next=/pacanido/v1/", true)]
    [InlineData(BaseUrl + "/pacanido/profiles/net.prdb/v10/", true)]
    [InlineData(BaseUrl + "/pacanido/profiles/net.prdb.json", true)]
    [InlineData("https://other.example.test/root/pacanido/profiles/net.prdb/v1/capabilities", false)]
    [InlineData("https://other.example.test/root/pacanido/v1/capabilities", false)]
    public async Task Credentials_AreBoundToTheApiHostAndPath(string url, bool rest)
    {
        using var handler = new Handler(request =>
        {
            Assert.Null(request.Headers.Authorization);
            Assert.Equal(rest, request.Headers.Contains("X-Api-Key"));
            return Task.FromResult(new HttpResponseMessage(HttpStatusCode.OK)
            {
                RequestMessage = request,
                Content = new StringContent("{}", Encoding.UTF8, "application/json"),
            });
        });
        var client = PrdbClientFactory.Create("test-key", BaseUrl, handler);
        await client.Pacanido.V1.Capabilities.WithUrl(url).GetAsync();
    }

    private sealed class Handler(Func<HttpRequestMessage, Task<HttpResponseMessage>> respond) : HttpMessageHandler
    {
        protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken) => respond(request);
    }
}
