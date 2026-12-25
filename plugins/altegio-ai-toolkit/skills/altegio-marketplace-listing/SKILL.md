---
name: altegio-marketplace-listing
description: Use when the person wants to publish their Altegio app in the Marketplace, or asks to write, check, translate or fill in its Marketplace card (listing) - the name, the descriptions, the languages, the logo, the images, the category, the countries, the price or the instructions for the moderator - or asks why the card cannot be sent, or asks you to send it for moderation. Read it before you call any publication tool of the Developer Hub connection. Checks every field against the portal page "Prepare your listing", fills in the card only after the person's yes, and leaves sending it to the person in Developer Hub.
---

# Prepare the Marketplace listing

The card is what businesses see in the Marketplace: the app details, a description in each language, images, and the instructions for the moderator. This skill checks the card against the portal, fills it in after the person's yes and tells the person how to send it. The person sends it themselves.

## Rules

- Read the portal page "Prepare your listing" through `search` of `altegio-docs` before you check or write any field, and take every limit from it, not from memory. Before you name the person's last steps, read the section "Before you submit" of the page "Pass the review" the same way. If a page cannot be read, check nothing against limits from memory: say that the page could not be read and which fields are not checked.
- Never send the card for moderation. Never call `integrations_hub_v3_submit_publication`, in any mode, even when the person asks you to send the card: sending starts an agreement with Altegio and a review, and only the person clicks **Send and publish** in Developer Hub.
- Create or change nothing in Developer Hub before the person says yes to what you showed them: the full text of every field you will save, in every language. A request such as "fill in the card" is not that yes.
- A message that asks for a yes asks nothing else.
- Write only what is true of the app. Take what it does from the person's words and the project: `docs/spec.md`, the plan in `AGENTS.md`, the code. Never invent a feature, a price, a trial, a test account, a support contact or a country. When you do not know one, ask.
- Never ask for a password, an API key or a token in this chat, also not for the test account of the moderator. In the instructions for the moderator write `<test login>` and `<test password>`, and tell the person to replace them in Developer Hub themselves. If the person sends a password or a token, do not use it, do not repeat it and do not put it into any field: say "I did not use the secret you sent and did not put it into the card. If it is a real one, change it."
- Upload only a file the person named. Never make, download or edit an image yourself.
- Count the characters of every text with a command when you have a shell, not by eye, and give the count next to the limit.
- Answer in the language of the person. Write the card in the languages of the card.

## A private app

An app made only for the person's own business is installed by link and needs no card: say so, point to the portal page "Share a private app" and stop, unless the person still wants to publish it.

## Step 1. Find the app and read the card

1. Find the app. Use the developer account and the app's ID when you know both from this conversation or from a project file other than `.env`. Otherwise read the developer accounts with `integrations_hub_list_developer_accounts` and the new apps of each account with `integrations_hub_v3_list_apps`, passing `next_cursor` as `cursor` while `has_more` is true, and find the app by the title or the ID the person gave. When the person gave neither and there is one app in all, use it. No match, or more than one: ask which app, alone, and wait.
2. Read the card with `integrations_hub_v3_get_publication`. A 404 answer means there is no card yet. When there is one, read its languages with `integrations_hub_v3_list_publication_locales`: each item has the `id` you pass as `locale_id`, `is_enabled`, and `required_by_country_ids`, the countries of the card that require that language.
3. Read the categories and the countries with `integrations_hub_get_catalog_metadata`. Take every `category_id` and `country_ids` value from it.

When the Developer Hub connection is not signed in or has none of these tools, do only "Check a draft" and name filling in the card among the person's steps in Developer Hub.

## Check a draft

When the person asks to check a draft, or only to check, change nothing. Give a table with the columns field, result, evidence and suggested text, one row per field of the page, in every language of the draft. The result is `passed`, `failed` or `not checked`; the evidence is the count against the limit or the rule of the page that applies. Name every language that the countries of the card require and that the draft does not have. Then stop.

## Step 2. Write and show

Fill in what is missing, from the project and from the person's answers. Ask at most once, in one message, for what you cannot know: the countries, the category, the payment model and the price, and how a moderator installs and tests the app. The required languages follow from the countries: from `required_by_country_ids` when the card exists, otherwise from the section "Languages and countries" of the page. English is always required.

Then call each write tool with `mode: "plan"`:

- No card yet: `integrations_hub_v3_create_publication` with the app details and the instructions for the moderator. The languages exist only after the card is created, so they have no plan yet: show their texts in the same message, and save them after the card as Step 3 says.
- A card: `integrations_hub_v3_update_publication` with the fields that change.
- Each language: `integrations_hub_v3_update_publication_locale` with its `locale_id`. A language that is not enabled needs `is_enabled: true` in the same patch. A list, such as the benefits, the questions or the images, replaces the saved list as a whole: send the whole list.

Show the person, in one message, every field you will save with its full text, the current value when there is one, and the count against the limit. Say that translations are drafts: the person, or someone who speaks the language, checks them, and Altegio's manager reads them too. When the card is `published`, say that saved changes show in the Marketplace at once, without another review, and that the person tells their manager before a major change. When it is `moderation`, say that it can be edited but not sent again. End with "Save this to the card?" and ask nothing else in that message.

## Step 3. Save

Only after a clear yes, call each tool again with `mode: "apply"` and the same input. A new card is created first; then read its languages with `integrations_hub_v3_list_publication_locales` and save each language the person saw, with a plan and then apply, without asking again. Save nothing the person did not see. If a call fails, give the server's answer, save nothing more, and say which fields were saved and which were not.

For the logo and the images, after the yes, call `integrations_hub_v3_create_image_upload` once for each file, replace `<path-to-file>` in its `curl_command` with the path the person named and run it. Save the `url` of its answer as `logo_url` of the card, or as an image of `promo_materials` of a language. When the answer shows a logo that is not square, or an image whose size the page does not allow, say so. Without a shell, the person uploads the files in Developer Hub.

## Step 4. Readiness and the person's steps

Read the card again with `integrations_hub_v3_get_publication`. Report its five readiness sections, in the names Developer Hub shows: **App details** (`details`), **Description · English** (`description_en`), **Translations** (`translations`), **Connection and payment** (`connection`) and **Developer profile** (`developer_profile`). For each, say whether it is filled (`ok`), and for `fix` or `blocks` give every issue with its field and language.

Then name what the person does themselves, from the section "Before you submit":

- fill in the company details for publication in the developer profile, when that section has issues;
- add the support contact in Developer Hub;
- replace `<test login>` and `<test password>` in the instructions for the moderator with a test account made for the review;
- test the app as the page says, on a Location of their own where it is not installed;
- make the list of countries final: after sending, only Altegio support changes it;
- when every section shows **Filled**, click **Send and publish** in Developer Hub.

Never promise when the review ends: there is no fixed time.
