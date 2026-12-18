{
  "results": [
    {
      "title": "Build a screen",
      "url": "https://developer.alteg.io/en/developers/app-screens",
      "content": "Build a screen\nAltegio opens your Page URL in a frame and adds a signed query: location_id, user_id, timestamp, entity_type, entity_id for places with an object, lang, user_team_member_id (may be empty), then signature, always last. Parameters of your own Page URL come first and are signed too; do not give them Altegio's names.\nCheck the link on your server, never in the browser. Take the query exactly as received, up to &signature=. The signature is the lowercase hex HMAC-SHA256 of the string frame. followed by that query; the key is the base64-decoded part of the webhook secret after whsec_ (ALTEGIO_WEBHOOK_SECRET). Compare in constant time. Refuse a link older than 12 hours, a parameter that appears twice, or a missing one. entity_type values: appointment, client, employee, service, digital_schedule, admin_page. In the client window entity_id is the client ID. Read that object with the installation token for the verified Location.\nAltegio shows the frame only after your page sends {type:'iframe_ready'} to https://app.alteg.io with postMessage; after 10 seconds without it the place says the app is not responding.\nSend commands to Altegio: the page posts {type, payload} to https://app.alteg.io, after iframe_ready, from the origin of the Page URL. show_notification: payload {type: success|info|warning|error, text: 1 to 200 characters}; Altegio shows its standard notification, at most 3 notifications in 10 seconds. open_record: payload {record_id: the appointment ID, a number}; opens the appointment. open_client: payload {client_id: the client ID, a number}; opens the client's card. Every payload can also have request_id, a string of up to 64 characters. Accept answers only from https://app.alteg.io: Altegio answers {type: 'command_result', payload: {command, request_id or null, status}}. status ok: done. invalid: the payload does not match; an ID is a positive whole number sent as a number. rate_limited: more than 3 notifications in 10 seconds; this one is not shown, send it later. refused: Altegio did not open the appointment or client, for example it does not exist or this user cannot open it. After open_record and open_client Altegio may close the page before the answer arrives: do not wait for ok. Altegio does not answer a message that came before iframe_ready, from another origin, or with a misspelled type."
    },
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
