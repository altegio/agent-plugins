{
  "results": [
    {
      "title": "Connect to the Integrations Hub MCP",
      "url": "https://developer.alteg.io/en"
    },
    {
      "title": "Online booking for clients",
      "url": "https://developer.alteg.io/en/client-booking",
      "content": "Prefer finding a free time and handing the client over to the business's booking page. That is not the same as booking inside the conversation: say which one you build."
    }
  ],
  "definition": {
    "openapi": "3.0.3",
    "info": {
      "title": "Business Management",
      "version": "3.0.0-preview",
      "description": "Scopes. A scope is a named permission of a key or a token.\n\n| Scope | Availability |\n|---|---|\n| Scopes without a mark in the flow lists | API keys and user tokens; installation tokens get only Location-level scopes. |\n| `locations:create` | Granted to nobody and left out of `scopes_supported`. |\n| `availability:read` | Granted to nobody and left out of `scopes_supported`: online booking will become a separate API with its own authorization. |"
    },
    "paths": {
      "/locations/{location_id}/accounts": {
        "get": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/appointments": {
        "get": {
          "x-altegio-status": "available"
        },
        "post": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/appointments/{appointment_id}": {
        "get": {
          "x-altegio-status": "available"
        },
        "patch": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/appointments/{appointment_id}/payment_methods/search": {
        "get": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/appointments/{appointment_id}/visit": {
        "get": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/appointments/{appointment_id}/cancel": {
        "post": {
          "x-altegio-status": "preview"
        }
      },
      "/locations/{location_id}/appointments/{appointment_id}/payments": {
        "post": {
          "x-altegio-status": "planned"
        }
      },
      "/locations/{location_id}/clients": {
        "get": {
          "x-altegio-status": "available"
        },
        "post": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/clients/{client_id}": {
        "get": {
          "x-altegio-status": "available"
        },
        "delete": {
          "x-altegio-status": "available"
        },
        "patch": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}": {
        "get": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/team_members": {
        "get": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/team_members/{team_member_id}": {
        "get": {
          "x-altegio-status": "available"
        },
        "delete": {
          "x-altegio-status": "available"
        },
        "patch": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/team_members/{team_member_id}/schedule": {
        "get": {
          "x-altegio-status": "available"
        },
        "patch": {
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/team_members/{team_member_id}/services": {
        "patch": {
          "x-altegio-status": "available"
        }
      },
      "/marketplace_apps/{marketplace_app_id}/installations/{location_id}/activate": {
        "post": {
          "x-altegio-status": "available",
          "requestBody": {
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "required": [
                    "installation_id"
                  ],
                  "properties": {
                    "installation_id": {
                      "type": "integer"
                    }
                  }
                }
              }
            }
          }
        }
      },
      "/locations/{location_id}/services": {
        "get": {
          "operationId": "listServices",
          "summary": "List services",
          "tags": [
            "Services"
          ],
          "security": [
            {
              "OAuth2": [
                "services:read"
              ]
            },
            {
              "ApiKey": []
            }
          ],
          "x-altegio-status": "available"
        }
      },
      "/locations/{location_id}/availability": {
        "get": {
          "operationId": "getAvailability",
          "summary": "Search free slots",
          "tags": [
            "Online Booking"
          ],
          "security": [
            {
              "OAuth2": [
                "availability:read"
              ]
            },
            {
              "ApiKey": []
            }
          ],
          "x-altegio-status": "preview",
          "description": "**Status: preview.** Requests for a Location not included in the preview get 404 `location_not_found`. The contract may still change.\n\nComputes the free start times for the given services within a date range of up to 7 days, optionally narrowed to one Team Member, by the same calculation as online booking."
        }
      },
      "/locations/{location_id}/availability/dates": {
        "get": {
          "operationId": "getAvailabilityDates",
          "summary": "Search dates with free slots",
          "tags": [
            "Online Booking"
          ],
          "security": [
            {
              "OAuth2": [
                "availability:read"
              ]
            },
            {
              "ApiKey": []
            }
          ],
          "x-altegio-status": "preview",
          "description": "**Status: preview.** Requests for a Location not included in the preview get 404 `location_not_found`. The contract may still change.\n\nReturns the dates within a range of up to 92 days on which the given services have at least one free slot."
        }
      }
    },
    "webhooks": {
      "installation.created": {
        "post": {
          "x-altegio-status": "available"
        }
      },
      "installation.deleted": {
        "post": {
          "x-altegio-status": "available"
        }
      },
      "installation.frozen": {
        "post": {
          "x-altegio-status": "available"
        }
      },
      "installation.unfrozen": {
        "post": {
          "x-altegio-status": "available"
        }
      },
      "installation.paid": {
        "post": {
          "x-altegio-status": "available"
        }
      }
    },
    "tags": [
      {
        "name": "Online Booking",
        "description": "Free appointment slots and the dates that have them, computed from Team Member schedules, existing appointments and service durations. Slots follow the Location's online booking rules, so a time that staff can still fill from the Digital schedule may be missing here.\n\nNo credential is granted `availability:read` yet, so these operations cannot be called. Online booking will become a separate API with its own authorization, and the contract of these operations will change."
      }
    ]
  }
}
