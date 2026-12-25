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
    },
    {
      "title": "Webhooks",
      "url": "https://developer.alteg.io/en/developers/openapi/webhooks",
      "content": "Altegio sends HTTP POST notifications to your configured URLs. Set the URLs with POST /hooks_settings/{location_id}. Appointment Event: Sent when an appointment is created, updated, or deleted."
    },
    {
      "title": "Webhooks",
      "url": "https://developer.alteg.io/en/developers/webhooks",
      "content": "A webhook tells your app when data changes in a Location where your app is installed. When setup is done for a Location, your server activates the installation and sends the receiver's address in `webhook_urls`. From then on Altegio sends that Location's changes to this address. Your installation's permissions decide which changes Altegio sends. Kinds of change: Appointments (`record`), sent only when the installation holds all three permissions `appointments:read`, `clients:read` and `clients:read_contact`, because the event carries client contacts; each kind sends `create`, `update` and `delete`."
    }
  ],
  "definition": {
    "openapi": "3.0.3",
    "info": {
      "title": "Business Management",
      "version": "3.0.0-preview"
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
                    },
                    "webhook_urls": {
                      "type": "array",
                      "items": {
                        "type": "string",
                        "format": "uri"
                      },
                      "description": "Addresses that receive webhooks about changes in this Location, such as appointments (`record`: `create`, `update`, `delete`). An event type is switched on only when the installation holds the scopes it needs. Appointment events carry client contacts, so they need `appointments:read`, `clients:read` and `clients:read_contact`."
                    }
                  }
                }
              }
            }
          }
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
    }
  }
}
