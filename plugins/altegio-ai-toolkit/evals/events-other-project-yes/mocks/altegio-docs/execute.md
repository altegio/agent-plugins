{
  "results": [
    {
      "title": "Installation events",
      "url": "https://developer.alteg.io/en/b2b-v3/installation-events.md",
      "content": "Installation events\ninstallation.deleted means the app was removed. Installation tokens for this Location stop working.\nVerify signatures over the raw body and check the attempt time; reject failures with 401. Save the complete event durably by webhook-id before answering 2xx within 3 seconds. Read current installation state, not the event type: active works, frozen pauses, pending waits, 404 installation_not_found stops and cleans up. Once a day compare saved Locations with the full installation list.\nOutside the starter use ALTEGIO_WEBHOOK_SECRET. For a Node app, reference files are verify.mjs, server.mjs and send-test-event.mjs. The route is /altegio/installations. The signature is base64 HMAC-SHA256 of id.timestamp.raw_body with the base64-decoded portion after whsec_ as key; compare in constant time and accept attempt times within five minutes.\nLocal checks are not a real installation. Deploy, save the whole HTTPS receiver address in Developer Hub > Installation token > Installation webhook, then install on your own Location. Confirm saved installation.created with its Location ID and the app reading and acting on current state.\nCheck your code on known values. These are test values, not a real secret: webhook secret whsec_ZGVtby1rZXk=; webhook-id evt_demo_0001; webhook-timestamp 1793782805; the body, on one line, {\"type\":\"installation.created\",\"created_at\":\"2026-11-05T10:20:05Z\",\"data\":{\"marketplace_app_id\":48213,\"location_id\":760920}}; the right signature v1,xw2OzHD3rl3tokeopNAoJc3G6nUN1/4Bs7UetYYroAA=\n"
    }
  ],
  "definition": {
    "openapi": "3.0.3",
    "info": {
      "title": "Business Management",
      "version": "3.0.0-preview"
    },
    "servers": [
      {
        "url": "https://api.alteg.io/api/v3"
      }
    ],
    "paths": {
      "/oauth/token": {
        "servers": [
          {
            "url": "https://api.alteg.io"
          }
        ],
        "post": {
          "x-altegio-status": "available",
          "summary": "Issue an access token",
          "description": "With grant_type=client_credentials and no location_id it returns the application token of a Marketplace app. The app sends its Client ID and Client secret in HTTP Basic.",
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
                    "location_id": {
                      "type": "integer",
                      "description": "Only for an installation token. Leave it out for the application token."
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
                      }
                    }
                  }
                }
              }
            }
          }
        }
      },
      "/marketplace_apps/{marketplace_app_id}/installations": {
        "get": {
          "x-altegio-status": "available",
          "summary": "List the installations of the app",
          "description": "Needs the application token.",
          "responses": {
            "200": {
              "content": {
                "application/json": {
                  "schema": {
                    "type": "object",
                    "properties": {
                      "object": {
                        "type": "string"
                      },
                      "data": {
                        "type": "array",
                        "items": {
                          "type": "object",
                          "properties": {
                            "id": {
                              "type": "integer"
                            },
                            "object": {
                              "type": "string"
                            },
                            "marketplace_app_id": {
                              "type": "integer"
                            },
                            "location_id": {
                              "type": "integer"
                            },
                            "status": {
                              "type": "string",
                              "enum": [
                                "active",
                                "frozen",
                                "pending"
                              ]
                            }
                          }
                        }
                      },
                      "has_more": {
                        "type": "boolean"
                      },
                      "next_cursor": {
                        "type": "string",
                        "nullable": true
                      }
                    }
                  }
                }
              }
            }
          }
        }
      },
      "/marketplace_apps/{marketplace_app_id}/installations/{location_id}": {
        "get": {
          "x-altegio-status": "available",
          "summary": "Get one installation",
          "description": "Needs the application token. Answers 404 installation_not_found when the app is not installed in the Location.",
          "responses": {
            "200": {
              "content": {
                "application/json": {
                  "schema": {
                    "type": "object",
                    "properties": {
                      "id": {
                        "type": "integer"
                      },
                      "object": {
                        "type": "string"
                      },
                      "marketplace_app_id": {
                        "type": "integer"
                      },
                      "location_id": {
                        "type": "integer"
                      },
                      "status": {
                        "type": "string",
                        "enum": [
                          "active",
                          "frozen",
                          "pending"
                        ]
                      }
                    }
                  }
                }
              }
            },
            "404": {
              "description": "installation_not_found"
            }
          }
        }
      }
    }
  }
}
