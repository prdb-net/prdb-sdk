using Microsoft.Kiota.Abstractions;
using Microsoft.Kiota.Abstractions.Authentication;

namespace Prdb.Sdk;

/// <summary>
/// Sends one credential on the configured host. Pacanido v1 requires bearer authentication
/// and rejects requests that also carry the REST API key header.
/// </summary>
internal sealed class ApiKeyHeaderAuthenticationProvider : IAuthenticationProvider
{
    private readonly string apiKey;
    private readonly AllowedHostsValidator validator;
    private readonly string[] pacanidoPrefixes;

    /// <param name="apiKey">The key to send.</param>
    /// <param name="allowedHost">The only host it may be sent to.</param>
    /// <param name="baseUrl">API root, including any deployment path.</param>
    internal ApiKeyHeaderAuthenticationProvider(string apiKey, string allowedHost, string baseUrl)
    {
        this.apiKey = apiKey;
        validator = new AllowedHostsValidator([allowedHost]);
        var root = new Uri(baseUrl).AbsolutePath.TrimEnd('/');
        pacanidoPrefixes = [root + "/pacanido/v1/", root + "/pacanido/profiles/net.prdb/v1/"];
    }

    /// <exception cref="InvalidOperationException">
    /// The request would carry the key over plain <c>http</c> to somewhere other than a loopback
    /// address. Construction rejects such a base URL, so this covers a URL that became insecure
    /// afterwards rather than anything a caller can reach directly.
    /// </exception>
    public Task AuthenticateRequestAsync(
        RequestInformation request,
        Dictionary<string, object>? additionalAuthenticationContext = null,
        CancellationToken cancellationToken = default)
    {
        ArgumentNullException.ThrowIfNull(request);

        request.Headers.Remove(PrdbClientFactory.ApiKeyHeader);
        request.Headers.Remove("Authorization");
        if (!validator.IsUrlHostValid(request.URI))
        {
            return Task.CompletedTask;
        }

        if (request.URI.Scheme != Uri.UriSchemeHttps && !PrdbClientFactory.IsLoopback(request.URI))
        {
            throw new InvalidOperationException(
                $"Refusing to send the API key to '{request.URI}': plain http is accepted only "
                + "for a loopback address.");
        }

        var (name, value) = Credential(request.URI);
        request.Headers.Add(name, value);

        return Task.CompletedTask;
    }

    private (string Name, string Value) Credential(Uri uri) =>
        Array.Exists(pacanidoPrefixes, prefix => uri.AbsolutePath.StartsWith(prefix, StringComparison.Ordinal))
            ? ("Authorization", $"Bearer {apiKey}")
            : (PrdbClientFactory.ApiKeyHeader, apiKey);

    // Kiota follows redirects below the provider. Only switch an existing credential
    // after the redirect handler has checked the origin.
    internal void OnRedirect(HttpRequestMessage request, Uri target)
    {
        if (!validator.IsUrlHostValid(target) ||
            (!request.Headers.Contains(PrdbClientFactory.ApiKeyHeader) && request.Headers.Authorization is null))
        {
            return;
        }
        request.Headers.Remove(PrdbClientFactory.ApiKeyHeader);
        request.Headers.Authorization = null;
        var (name, value) = Credential(target);
        request.Headers.Add(name, value);
    }
}
