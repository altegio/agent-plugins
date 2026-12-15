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
