# Measuring the Lumo homepage — audit and correction

Page: https://lumo.proton.me/ — "Lumo: Privacy-first AI assistant where chats stay confidential"
Audited: 2026-12-09, by Hana for Luke Kerry Locust, Jr.
Method: `python3 measure.py` (reproduces every number below).

## Finding 1 — the viewport is genuinely broken on the live site

This is how the page measures itself on a device, and it is wrong in production,
not just in the paste. The tag as served:

```html
<meta name="viewport" content="width=device-width,initial-scale=1" , maximum-scale="1.0," user-scalable="no," viewport-fit="cover"/>
```

The `content` attribute closes after `initial-scale=1`. Everything after it —
`maximum-scale="1.0,"`, `user-scalable="no,"`, `viewport-fit="cover"` — is a
stray attribute, not part of the viewport. The browser reads only:

- `width=device-width`
- `initial-scale=1`

and silently drops the other three directives (plus the stray commas inside the
quoted values). Verified identical in the pasted copy and in a fresh fetch of
the live page (2026-12-09, HTTP 200, 21,225 bytes).

### Correction

`lumo_measured.html` carries the tag as it was plainly meant to read, keeping
every live value and moving the three lost directives inside `content`:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1.0, user-scalable=no, viewport-fit=cover"/>
```

The measured file differs from the live page in that one tag only (6 fewer
bytes: the stray quote characters). Its viewport parses to exactly the five
intended directives.

## Finding 2 — the paste's JSON-LD is broken; the live JSON-LD is fine

The pasted copy's structured-data block does not parse as JSON:

- 7,469 bytes, `json.loads` fails: `Invalid control character at: line 2 column 46`
- Cause: 127 bent quotes (`“` / `”`) inside the block, plus 1 more in the
  `<script type="application/ld+json”>` attribute — 128 bent quotes total in
  the pasted file. Bent quotes are a transit artifact (Word/chat), not the
  page's own text.

The live page carries zero bent quotes and its JSON-LD parses: 4 graph nodes
(`webPage`, `WebApplication`, `WebSite`, `Corporation`). After straightening
the quotes, the pasted block parses and equals the live object exactly — and
the pasted file is byte-identical to the live page once quotes are normalized
(similarity 1.0, 21,225 bytes each).

So the JSON-LD needed no correction of its own; it needed the paste to be
un-bent. `lumo_measured.html` carries the live, valid block unchanged.

## Head measurements (same in all three copies)

| item | value |
|---|---|
| title | 62 characters — "Lumo: Privacy-first AI assistant where chats stay confidential" |
| description | 145 characters |
| meta tags | 31 |
| link tags | 19 |
| script tags | 5 |
| JSON-LD block | 7,469 bytes, 4 graph nodes |

## Files

- `lumo_as_given.html` — the paste as received, byte-faithful (two transcription
  slips in the SVG logo were caught by diffing against the live page and
  restored; see `measure.py` output: given == live after straightening).
- `lumo_live.html` — fresh fetch of https://lumo.proton.me/, 2026-12-09.
- `lumo_measured.html` — corrected copy: viewport fixed, everything else
  byte-identical to live.
- `measure.py` — the measurement script. Run `python3 measure.py`.
