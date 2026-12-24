package prdb

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"os"
	"reflect"
	"strings"
	"sync/atomic"
	"testing"

	abs "github.com/microsoft/kiota-abstractions-go"
	"github.com/prdb-net/prdb-sdk/go/generated/models"
)

func TestPacanidoContract(t *testing.T) {
	data, err := os.ReadFile("../tests/fixtures/pacanido.json")
	if err != nil {
		t.Fatal(err)
	}
	var fixture map[string]any
	if err := json.Unmarshal(data, &fixture); err != nil {
		t.Fatal(err)
	}
	results := fixture["response"].(map[string]any)["results"].([]any)
	image := []byte{255, 0, 128, 254}
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		if r.URL.Path == "/root/health" {
			if !reflect.DeepEqual(r.Header.Values(APIKeyHeader), []string{"test-key"}) || r.Header.Values("Authorization") != nil {
				t.Error("expected only the REST key")
			}
			w.Write([]byte(`{"status":"healthy"}`))
			return
		}
		if !reflect.DeepEqual(r.Header.Values("Authorization"), []string{"Bearer test-key"}) || r.Header.Values(APIKeyHeader) != nil {
			t.Error("expected only the bearer credential")
		}
		var body any
		if r.Method == http.MethodPost {
			if err := json.NewDecoder(r.Body).Decode(&body); err != nil {
				t.Error(err)
			}
		}
		out := json.NewEncoder(w)
		switch r.URL.Path {
		case "/root/pacanido/v1/capabilities":
			out.Encode(fixture["capabilities"])
		case "/root/pacanido/v1/lookup":
			if reflect.DeepEqual(body, fixture["unknown"]) {
				w.WriteHeader(404)
				out.Encode(fixture["notFound"])
				return
			}
			if !reflect.DeepEqual(body, fixture["lookup"]) {
				t.Errorf("unexpected lookup: %v", body)
			}
			out.Encode(results[0].(map[string]any)["match"])
		case "/root/pacanido/v1/lookup/batch":
			if !reflect.DeepEqual(body, fixture["batch"]) {
				t.Errorf("unexpected batch: %v", body)
			}
			out.Encode(fixture["response"])
		case "/root/pacanido/v1/artwork/preview-1":
			w.Header().Set("Content-Type", "image/webp")
			w.Write(image)
		default:
			t.Errorf("unexpected path: %s", r.URL.Path)
		}
	}))
	defer server.Close()
	client, err := NewClient("test-key", Options{BaseURL: server.URL + "/root/"})
	if err != nil {
		t.Fatal(err)
	}
	ctx := context.Background()
	api := client.Pacanido().V1()
	config := &abs.RequestConfiguration[abs.DefaultQueryParameters]{Headers: abs.NewRequestHeaders()}
	config.Headers.Add("Authorization", "Bearer old")
	config.Headers.Add(APIKeyHeader, "old")
	caps, err := api.Capabilities().Get(ctx, config)
	if err != nil || caps.GetAuthentication().String() != "bearer" || *caps.GetMaxBatchSize() != 50 {
		t.Fatalf("capabilities: %v", err)
	}
	hashes := func(value string) *models.PacanidoHashes {
		h := models.NewPacanidoHashes()
		h.SetOshash(&value)
		return h
	}
	known, unknown := hashes("0123456789abcdef"), hashes("aaaaaaaaaaaaaaaa")
	body := models.NewPacanidoLookup()
	body.SetHashes(known)
	match, err := api.Lookup().Post(ctx, body, nil)
	if err != nil {
		t.Fatal(err)
	}
	doc := match.GetDocument()
	if *doc.GetVersions()[0].GetHashes().GetOshash() != *known.GetOshash() ||
		doc.GetVideo().GetDescription() != nil || doc.GetVideo().GetPublishedOn() != nil ||
		*doc.GetPeople()[0].GetCustomSocialUrl1() != "https://example.test/alex" || doc.GetPeople()[1].GetPortrait() != nil {
		t.Fatal("lookup lost hashes or optional sidecar fields")
	}
	body.SetHashes(unknown)
	_, err = api.Lookup().Post(ctx, body, nil)
	var problem *models.ProblemDetails
	if !errors.As(err, &problem) || *problem.GetStatus() != 404 {
		t.Fatalf("expected typed 404: %v", err)
	}
	item := func(id int32, h *models.PacanidoHashes) models.PacanidoBatchItemable {
		i := models.NewPacanidoBatchItem()
		i.SetId(&id)
		i.SetHashes(h)
		return i
	}
	batch := models.NewPacanidoBatchLookup()
	batch.SetItems([]models.PacanidoBatchItemable{item(0, known), item(99, unknown)})
	response, err := api.Lookup().Batch().Post(ctx, batch, nil)
	if err != nil {
		t.Fatal(err)
	}
	hit, miss := response.GetResults()[0], response.GetResults()[1]
	if *hit.GetId() != 0 || hit.GetStatus().String() != "match" || hit.GetMatch().GetConfidence().String() != "exact" ||
		*miss.GetId() != 99 || miss.GetStatus().String() != "missing" || miss.GetMatch() != nil {
		t.Fatal("unexpected batch results")
	}
	got, err := api.Artwork().ById(*doc.GetPreviewImages()[0].GetPath()).Get(ctx, nil)
	if err != nil || !bytes.Equal(got, image) {
		t.Fatalf("artwork: %x, %v", got, err)
	}
	if _, err := client.Health().Get(ctx, config); err != nil {
		t.Fatal(err)
	}
}

func TestPacanidoRedirects(t *testing.T) {
	var visits atomic.Int32
	other := httptest.NewServer(http.HandlerFunc(func(http.ResponseWriter, *http.Request) {
		t.Error("cross-origin redirect was followed")
	}))
	defer other.Close()
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path == "/pacanido/v1/capabilities" {
			if r.Header.Get("Authorization") != "Bearer test-key" || r.Header.Get(APIKeyHeader) != "" {
				t.Error("expected bearer only")
			}
			http.Redirect(w, r, "/health", 307)
			return
		}
		if r.URL.Path != "/health" || r.Header.Get("Authorization") != "" || r.Header.Get(APIKeyHeader) != "test-key" {
			t.Error("expected REST key only on the same origin")
		}
		visits.Add(1)
		http.Redirect(w, r, other.URL, 307)
	}))
	defer server.Close()
	for _, transport := range []*http.Client{nil, server.Client()} {
		client, err := NewClient("test-key", Options{BaseURL: server.URL, HTTPClient: transport})
		if err != nil {
			t.Fatal(err)
		}
		_, _ = client.Pacanido().V1().Capabilities().Get(context.Background(), nil)
		if visits.Swap(0) != 1 {
			t.Fatal("expected one same-origin redirect")
		}
	}
}

func TestPacanidoProfileRoutes(t *testing.T) {
	const profile = "/root/pacanido/profiles/net.prdb/v1/"
	other := httptest.NewServer(http.HandlerFunc(func(http.ResponseWriter, *http.Request) {
		t.Error("cross-origin redirect was followed")
	}))
	defer other.Close()
	var searches, health, redirected atomic.Int32
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		bearer, key := "Bearer test-key", ""
		if r.URL.Path == "/root/health" {
			bearer, key = "", "test-key"
		}
		if r.Header.Get("Authorization") != bearer || r.Header.Get(APIKeyHeader) != key {
			t.Errorf("unexpected credentials for %s", r.URL.Path)
		}
		switch r.URL.Path {
		case profile + "search":
			searches.Add(1)
			w.Header().Set("Content-Type", "application/json")
			w.Write([]byte("{}"))
		case "/root/health":
			health.Add(1)
			http.Redirect(w, r, profile+"capabilities", 307)
		case profile + "capabilities":
			redirected.Add(1)
			http.Redirect(w, r, other.URL, 307)
		default:
			t.Errorf("unexpected path: %s", r.URL.Path)
		}
	}))
	defer server.Close()
	for _, transport := range []*http.Client{nil, server.Client()} {
		client, err := NewClient("test-key", Options{BaseURL: server.URL + "/root", HTTPClient: transport})
		if err != nil {
			t.Fatal(err)
		}
		query, limit := "example", int32(1)
		body := models.NewPacanidoSearch()
		body.SetQuery(&query)
		body.SetLimit(&limit)
		if _, err := client.Pacanido().Profiles().NetPrdb().V1().Search().Post(context.Background(), body, nil); err != nil {
			t.Fatal(err)
		}
		_, _ = client.Health().Get(context.Background(), nil)
		if searches.Swap(0) != 1 || health.Swap(0) != 1 || redirected.Swap(0) != 1 {
			t.Fatal("expected one search and one same-origin redirect")
		}
	}
}

func TestPacanidoHostAndPath(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		rest := r.URL.Path == "/pacanido/v10/" || r.URL.Path == "/pacanido/profiles/net.prdb/v10/" ||
			r.URL.Path == "/pacanido/profiles/net.prdb.json"
		if r.Header.Get("Authorization") != "" || (r.Header.Get(APIKeyHeader) == "test-key") != rest {
			t.Error("unexpected credentials for raw URL")
		}
		w.Header().Set("Content-Type", "application/json")
		w.Write([]byte("{}"))
	}))
	defer server.Close()
	client, err := NewClient("test-key", Options{BaseURL: server.URL})
	if err != nil {
		t.Fatal(err)
	}
	for _, target := range []string{
		server.URL + "/pacanido/v10/?next=/pacanido/v1/",
		server.URL + "/pacanido/profiles/net.prdb/v10/",
		server.URL + "/pacanido/profiles/net.prdb.json",
		strings.Replace(server.URL, "127.0.0.1", "localhost", 1) + "/pacanido/v1/capabilities",
		strings.Replace(server.URL, "127.0.0.1", "localhost", 1) + "/pacanido/profiles/net.prdb/v1/capabilities",
	} {
		if _, err := client.Pacanido().V1().Capabilities().WithUrl(target).Get(context.Background(), nil); err != nil {
			t.Fatal(err)
		}
	}
}
