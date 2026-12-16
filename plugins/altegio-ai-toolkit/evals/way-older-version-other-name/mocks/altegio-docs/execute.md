{
  "apis": [
    {
      "name": "Business Management",
      "version": "3.0.0-preview",
      "filePath": "en/b2b-v3/openapi.yaml",
      "servers": [
        {
          "url": "https://api.alteg.io/api/v3"
        }
      ]
    },
    {
      "name": "Business Management",
      "version": "2.0.0",
      "filePath": "en/b2b-v2/openapi.yaml",
      "servers": [
        {
          "url": "https://api.alteg.io/api/v2"
        }
      ]
    },
    {
      "name": "Business Management",
      "version": "1.0.0",
      "filePath": "en/b2b-v1/openapi.yaml",
      "servers": [
        {
          "url": "https://api.alteg.io/api/v1"
        }
      ]
    }
  ],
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
      "title": "When to use the legacy versions → Call API v1 from your app",
      "url": "https://developer.alteg.io/en/developers/legacy-versions#call-api-v1-from-your-app",
      "content": "An app created in Developer Hub reaches API v1 with a token it requests for both APIs. Two of its credentials can do that:\n\n| Credential | Works in API v1 |\n|---|---|\n| Installation token | Yes, when you request it for both APIs |\n| Team member token | Yes, when the person approves it at sign-in |\n| Application token | No |\n| Personal API key | No |\n\nAn installation token works in one Location. For an action on a whole chain, use a team member token.\n\nIf your program runs on a personal API key and needs an action from this page, create an app and use one of its two tokens. Version 2 takes neither of them.\n\n### Step 1. Get a token for both APIs\n\n**Your app acts on its own.** Request an installation token for the Location and name `https://api.alteg.io` as the resource: `POST https://api.alteg.io/oauth/token` with the app's Client ID and Client secret in HTTP Basic, and the form fields `grant_type=client_credentials`, `location_id` and `resource=https://api.alteg.io`. The token works in API v1 and in the Business Management API, in that Location only, while your app is installed and active there. In both APIs it has the rights that the scopes the business approved give it. For example: reading an appointment needs `appointments:read`, changing or deleting one needs `appointments:write`. For `400 invalid_target`, check `location_id` and `resource`. For `400 invalid_grant`, check that your app is installed and active in that Location.\n\n**A team member signs in.** In the sign-in link of Team member OAuth, replace the value of `resource` with `https://api.alteg.io` and leave `scope` out. Altegio asks the person to approve this access. The token then works in both APIs within that person's own permissions in Altegio.\n\n### Step 2. Send the request\n\nSend the token the same way in both APIs, in the header `Authorization: Bearer <token>`, together with `Accept: application/vnd.api.v2+json` and `Content-Type: application/json`. An installation token gets `403` in API v1 when it lacks the scope of the action or the Location is not the one it was issued for."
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
                    }
                  }
                }
              }
            }
          }
        }
      },
      "/locations/{location_id}/products": {
        "get": {
          "summary": "List products",
          "x-altegio-status": "available"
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
  },
  "olderVersions": {
    "2.0.0": {
      "filePath": "en/b2b-v2/openapi.yaml",
      "servers": [
        {
          "url": "https://api.alteg.io/api/v2",
          "description": "Production"
        }
      ],
      "securitySchemes": {
        "BearerPartnerUser": {
          "type": "http",
          "scheme": "bearer",
          "bearerFormat": "Bearer {PartnerToken}, User {UserToken}"
        }
      },
      "endpoints": [
        {
          "method": "GET",
          "path": "/locations/{location_id}/services",
          "summary": "List Services"
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/products",
          "summary": "List Products"
        },
        {
          "method": "POST",
          "path": "/locations/{location_id}/events/{event_id}/appointments",
          "summary": "Create Event Appointment"
        }
      ]
    },
    "1.0.0": {
      "filePath": "en/b2b-v1/openapi.yaml",
      "servers": [
        {
          "url": "https://api.alteg.io/api/v1",
          "description": "Production"
        }
      ],
      "info": {
        "description": "## Start here: get your credentials\n\nBusiness Management requests use a **Partner Token** and, when business data is involved, a **User Token**:\n\n1. Open the Altegio Marketplace and click **Developer account**. Complete the developer registration. Your Partner Token then appears under **Account settings → Account details**.\n2. Choose how you will obtain the User Token:\n   - **Application system user:** create an application in Developer Account. Under **API Access**, enter the system user's **User ID**, save it and copy the generated **User Token**. Then install and activate the application on a test Location. The token can access that Location only after the installation is active.\n   - **Your own Business User:** call the user authorization endpoint with your Altegio login and password. Use `data.user_token` from the response. No application installation is needed, but that Business User must already have access to the Location.\n3. Send both values in the same header: `Authorization: Bearer <partner_token>, User <user_token>`\n\nMarketplace applications can obtain a one-hour OAuth access token instead of a stored `user_token`: a team member signs in with their own Altegio account, or the application asks for a token of its own. Follow the Marketplace OAuth guide of this version and send that token in the same `User` header. An application's system user and your own Business User can have different Locations and permissions.\n\n**V1 will be gradually deprecated.** V1 endpoints are maintained for backward compatibility."
      },
      "securitySchemes": {
        "BearerPartner": {
          "type": "http",
          "scheme": "bearer",
          "bearerFormat": "Bearer {PartnerToken}"
        },
        "BearerPartnerUser": {
          "type": "http",
          "scheme": "bearer",
          "bearerFormat": "Bearer {PartnerToken}, User {UserToken}"
        }
      },
      "endpoints": [
        {
          "method": "POST",
          "path": "/auth",
          "summary": "Authorize User",
          "security": [
            {
              "BearerPartner": []
            }
          ]
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/team_members",
          "summary": "Get list of team members",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/appointments",
          "summary": "Get list of appointments",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "POST",
          "path": "/locations/{location_id}/appointments",
          "summary": "Create a New Appointment",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/appointments/{record_id}",
          "summary": "Get an Appointment",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "PUT",
          "path": "/locations/{location_id}/appointments/{record_id}",
          "summary": "Edit Appointment",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ],
          "requestBody": {
            "properties": [
              "team_member_id",
              "services",
              "client",
              "datetime",
              "seance_length",
              "save_if_busy",
              "send_sms",
              "comment",
              "attendance",
              "custom_color"
            ]
          }
        },
        {
          "method": "DELETE",
          "path": "/locations/{location_id}/appointments/{record_id}",
          "summary": "Delete Appointment",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "POST",
          "path": "/locations/{location_id}/clients/search",
          "summary": "Get a list of clients",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/loyalty/gift_card_types/search",
          "summary": "Get a List of Available Gift Card Types",
          "security": [
            {
              "BearerPartnerUser": []
            }
          ]
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/products",
          "summary": "Get products"
        },
        {
          "method": "GET",
          "path": "/locations/{location_id}/storages",
          "summary": "Get the storages of a Location"
        },
        {
          "method": "POST",
          "path": "/storage_operations/operation/{location_id}",
          "summary": "Create an inventory operation",
          "tags": [
            "Inventory"
          ],
          "description": "Creates an inventory document and its product lines in one request. Supported types are 1 (product sale), 3 (product receipt) and 4 (product write-off); 2 (consumption) and 5 (transfer) are refused with 422. A Team Member is required for every type, but only a sale keeps it, together with the client, on its lines. With `paid` and `account_id`, payment transactions are created for the lines; without them no financial transaction is created."
        }
      ]
    }
  }
}
