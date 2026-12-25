{
  "results": [
    {
      "title": "Connect to the Integrations Hub MCP",
      "url": "https://developer.alteg.io/en"
    },
    {
      "title": "Business Management API reference: appointments",
      "url": "https://developer.alteg.io/en/b2b-v3/openapi",
      "content": "Business Management API, version 3.0.0-preview (part of the reference)\n\nBase URL: https://api.alteg.io/api/v3\nAuthorization: send the access token of the signed-in person in the header `Authorization: Bearer <access_token>`.\nErrors come as `application/problem+json` with a `code` field. Documented statuses: 401, 403, 404, 422, 429, 500, 503.\n\nGET /locations/{location_id}/appointments (listAppointments, status available, scope appointments:read)\nPath: location_id (required).\nQuery: starts_at_from and starts_at_to (RFC 3339; from is inclusive, to is exclusive), include[] (team_member), limit (1 to 100, default 25), cursor.\nAnswer: {\"data\": [Appointment], \"has_more\": boolean, \"next_cursor\": string or null}\nAppointment fields: id, starts_at, duration_seconds, status (waiting, confirmed, arrived, no_show), team_member_id, service_ids, team_member {id, name} (only with include[]=team_member)."
    }
  ],
  "definition": {
    "openapi": "3.0.3",
    "info": {
      "title": "Business Management",
      "version": "3.0.0-preview",
      "description": "## Authorization Code + PKCE (user-delegated: agents, MCP hosts, applications)\n\nFor applications and agent hosts acting on behalf of a specific Business User.\n\n1. Redirect the user's browser to `GET /oauth/authorize` with `client_id`, `redirect_uri`, `scope`, `state`, `resource` (RFC 8707) and a PKCE `code_challenge` (S256).\n2. The user logs in with their Altegio account.\n3. A **consent screen** shows who is asking and every Location and chain the user has access to; each one lists the requested scopes that the user's own permissions there allow. There is no per-Location choice: the user grants the whole set or declines.\n4. The browser is redirected back to your `redirect_uri` with a short-lived, one-time authorization `code`, your `state` and `iss`, the `issuer` from the authorization server metadata (RFC 9207). Compare `iss` with the `issuer` you recorded before exchanging the code.\n5. Exchange the code at `POST /oauth/token` with `grant_type=authorization_code` and the PKCE `code_verifier`: the response contains an access token (valid for one hour) and a **rotating refresh token** (30 days per token, 90 days per family).\n6. Refresh with `grant_type=refresh_token`. Every use rotates the refresh token; replaying an already-used refresh token revokes the whole token family.\n\n`GET /oauth/authorize` is a **browser flow** (HTML login and consent pages), so it is described here, not as an operation."
    },
    "servers": [
      {
        "url": "https://api.alteg.io/api/v3",
        "description": "Resource API"
      }
    ],
    "paths": {
      "/.well-known/oauth-authorization-server": {
        "servers": [
          {
            "url": "https://api.alteg.io",
            "description": "Authorization server"
          }
        ],
        "get": {
          "operationId": "getOAuthAuthorizationServerMetadata",
          "summary": "Get authorization server metadata",
          "x-altegio-status": "available",
          "security": [],
          "description": "Machine-readable OAuth 2.0 authorization server metadata (RFC 8414): endpoint URLs, supported grant types, PKCE methods, and scopes. Agents and MCP hosts use this document to discover the authorization and token endpoints automatically.",
          "responses": {
            "200": {
              "description": "Authorization server metadata.",
              "content": {
                "application/json": {
                  "example": {
                    "issuer": "https://api.alteg.io",
                    "authorization_endpoint": "https://api.alteg.io/oauth/authorize",
                    "token_endpoint": "https://api.alteg.io/oauth/token",
                    "revocation_endpoint": "https://api.alteg.io/oauth/revoke",
                    "response_types_supported": [
                      "code"
                    ],
                    "grant_types_supported": [
                      "authorization_code",
                      "refresh_token",
                      "client_credentials"
                    ],
                    "code_challenge_methods_supported": [
                      "S256"
                    ]
                  }
                }
              }
            }
          }
        }
      },
      "/oauth/token": {
        "servers": [
          {
            "url": "https://api.alteg.io",
            "description": "Authorization server"
          }
        ],
        "post": {
          "operationId": "createOAuthToken",
          "summary": "Issue an access token",
          "x-altegio-status": "available",
          "description": "OAuth 2.0 token endpoint (RFC 6749). `authorization_code`: exchange a code obtained from the browser `GET /oauth/authorize` flow (PKCE `code_verifier` required); returns an access token and a rotating refresh token. `refresh_token`: rotate a refresh token. Confidential clients authenticate with HTTP Basic (`client_secret_basic`) or send `client_id` and `client_secret` in the form body. There is no password grant. Errors use the standard OAuth 2.0 error object, not `application/problem+json`.",
          "requestBody": {
            "content": {
              "application/x-www-form-urlencoded": {
                "schema": {
                  "type": "object",
                  "required": [
                    "grant_type"
                  ],
                  "properties": {
                    "grant_type": {
                      "type": "string",
                      "enum": [
                        "authorization_code",
                        "refresh_token",
                        "client_credentials"
                      ]
                    },
                    "code": {
                      "type": "string"
                    },
                    "redirect_uri": {
                      "type": "string"
                    },
                    "code_verifier": {
                      "type": "string"
                    },
                    "refresh_token": {
                      "type": "string"
                    },
                    "client_id": {
                      "type": "string"
                    },
                    "client_secret": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "responses": {
            "200": {
              "content": {
                "application/json": {
                  "schema": {
                    "type": "object",
                    "properties": {
                      "access_token": {
                        "type": "string"
                      },
                      "token_type": {
                        "type": "string"
                      },
                      "expires_in": {
                        "type": "integer"
                      },
                      "refresh_token": {
                        "type": "string"
                      },
                      "scope": {
                        "type": "string"
                      }
                    }
                  }
                }
              }
            }
          }
        }
      },
      "/locations/{location_id}/appointments": {
        "get": {
          "operationId": "listAppointments",
          "summary": "List appointments",
          "x-altegio-status": "available",
          "security": [
            {
              "OAuth2": [
                "appointments:read"
              ]
            },
            {
              "ApiKey": []
            }
          ]
        }
      },
      "/oauth/accessible-resources": {
        "servers": [
          {
            "url": "https://api.alteg.io",
            "description": "Authorization server"
          }
        ],
        "get": {
          "operationId": "listAccessibleResources",
          "summary": "List the resources the current token can access",
          "x-altegio-status": "available",
          "description": "Returns the chains and Locations the access token can work with, each with the scopes granted there. Send the access token as `Authorization: Bearer <token>`. Call it after sign-in to learn which Locations the person can open.",
          "security": [
            {
              "OAuth2": []
            },
            {
              "ApiKey": []
            }
          ],
          "responses": {
            "200": {
              "description": "The resources of the token",
              "content": {
                "application/json": {
                  "example": {
                    "object": "list",
                    "data": [
                      {
                        "object": "accessible_resource",
                        "type": "chain",
                        "id": 42,
                        "name": "Lumière",
                        "main_chain_id": null,
                        "scopes": [
                          "chain_services:read"
                        ]
                      },
                      {
                        "object": "accessible_resource",
                        "type": "location",
                        "id": 10,
                        "name": "Lumière Centre",
                        "main_chain_id": 42,
                        "scopes": [
                          "appointments:read"
                        ]
                      },
                      {
                        "object": "accessible_resource",
                        "type": "location",
                        "id": 11,
                        "name": "Lumière Riverside",
                        "main_chain_id": 42,
                        "scopes": [
                          "appointments:read"
                        ]
                      }
                    ]
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
