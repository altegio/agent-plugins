{
  "results": [
    {
      "title": "Installation events",
      "url": "https://developer.alteg.io/en/b2b-v3/installation-events.md",
      "content": "Installation events\ninstallation.deleted means the app was removed. Installation tokens for this Location stop working.\nVerify signatures over the raw body and check the attempt time; reject failures with 401. Save the complete event durably by webhook-id before answering 2xx within 3 seconds. Read current installation state, not the event type: active works, frozen pauses, pending waits, 404 installation_not_found stops and cleans up. Once a day compare saved Locations with the full installation list.\nOutside the starter use ALTEGIO_WEBHOOK_SECRET. For a Node app, reference files are verify.mjs, server.mjs and send-test-event.mjs. The route is /altegio/installations. The signature is base64 HMAC-SHA256 of id.timestamp.raw_body with the base64-decoded portion after whsec_ as key; compare in constant time and accept attempt times within five minutes.\nLocal checks are not a real installation. Deploy, save the whole HTTPS receiver address in Developer Hub > Installation token > Installation webhook, then install on your own Location. Confirm saved installation.created with its Location ID and the app reading and acting on current state.\n"
    }
  ]
}
