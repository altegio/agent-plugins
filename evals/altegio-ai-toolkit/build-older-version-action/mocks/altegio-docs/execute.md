{
  "results": [
    {
      "title": "Connect to the Integrations Hub MCP",
      "url": "https://developer.alteg.io/en"
    },
    {
      "title": "Business Management API reference: appointments and team members",
      "url": "https://developer.alteg.io/en/b2b-v3/openapi",
      "content": "Business Management API, version 3.0.0-preview (part of the reference)\n\nBase URL: https://api.alteg.io/api/v3\nAuthorization: send the personal API key in the header `Authorization: Bearer <key>`.\nErrors come as `application/problem+json` with a `code` field. Documented statuses: 401, 403, 404, 422, 429, 500, 503.\n\nGET /locations/{location_id}/appointments (listAppointments, status available)\nPath: location_id (required).\nQuery: starts_at_from and starts_at_to (RFC 3339; from is inclusive, to is exclusive), include[] (team_member), limit (1 to 100, default 25), cursor.\nAnswer: {\"data\": [Appointment], \"has_more\": boolean, \"next_cursor\": string or null}\nAppointment fields: id, starts_at, duration_seconds, status (waiting, confirmed, arrived, no_show), team_member_id, service_ids, team_member {id, name} (only with include[]=team_member).\nCanceled appointments are not returned by default.\n\nGET /locations/{location_id}/team_members (listTeamMembers, status available)\nPath: location_id (required).\nQuery: limit (1 to 100, default 25), cursor.\nAnswer: {\"data\": [TeamMember], \"has_more\": boolean, \"next_cursor\": string or null}\nTeamMember fields: id, name."
    },
    {
      "title": "Business Management API reference, version 1.0.0: credentials and appointments",
      "url": "https://developer.alteg.io/en/b2b-v1/openapi",
      "content": "Business Management API, version 1.0.0 (part of the reference). The actions of this version carry no status.\n\nBase URL: https://api.alteg.io/api/v1\nStart here: get your credentials. Requests use a Partner Token and, when business data is involved, a User Token.\n1. Open the Altegio Marketplace and click Developer account. Complete the developer registration. Your Partner Token then appears under Account settings → Account details.\n2. The User Token: either create an application in Developer Account and copy the User Token of its system user under API Access, then install the application on the Location; or, for your own Business User, call the user authorization endpoint with your Altegio login and password and use data.user_token from the response.\n3. Send both values in the same header: `Authorization: Bearer <partner_token>, User <user_token>`.\nA key or token of version 3 does not work with version 1.\nEvery request also sends `Accept: application/vnd.api.v2+json`; a request with a body sends `Content-Type: application/json`.\nErrors come as {\"success\": false, \"data\": null, \"meta\": {\"message\": string}}. Documented statuses: 400, 401, 403, 404, 422.\n\nGET /locations/{location_id}/appointments/{record_id} (Get an Appointment)\nPath: location_id (required), record_id (required): the appointment ID, the same number as the appointment id of version 3.\nAnswer: {\"success\": true, \"data\": Appointment}\nAppointment fields: id, staff_id, services [{id, cost, discount}], client {phone, name, email}, datetime (ISO 8601 with offset), seance_length (seconds), attendance, comment.\n\nPUT /locations/{location_id}/appointments/{record_id} (Edit Appointment)\nFully updates an Appointment. This is not a partial update: resend staff_id, services, client, datetime and seance_length, also when only one of them changes. A missing required field returns 422.\nBody: staff_id (number, the Team Member ID), services [{id, cost, discount}], client {phone, name, email}, datetime, seance_length, save_if_busy (boolean), send_sms (boolean), attendance (number), comment (string).\nAnswer: 201 with {\"success\": true, \"data\": Appointment}."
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
      }
    }
  }
}
