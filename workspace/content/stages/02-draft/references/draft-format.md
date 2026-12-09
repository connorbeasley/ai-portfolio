# Draft File Format

Save as `output/<slug>.md`. Headings are field names from build 02 `models.md`. Stage 03 maps each heading straight into the fixture, so keep them exactly as written. Everything under "Interview prep" stays off the site.

```
# Draft: <slug>
Status: draft | approved        (I set approved)
Registry id: <id>

## title
<D1>

## course_label
<optional; blank line if none>

## summary
<D2, one sentence>

## business_problem
<D3, paragraphs separated by a blank line>

## tools
<skill slugs, comma separated, in the order to show them>

## key_features
<D5, one feature per line, no bullets or dashes at the start>

## role
<D6>

## challenge
<D7>

## lessons_learned
<D8>

## image
<static path to the cover, e.g. img/projects/<slug>/01-cover.png>

## image_alt
<alt text for the cover>

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|

## github_url
## demo_url
## demo_label
## demo_note
## related_label
## date_completed
<YYYY-MM-DD, first of the month is fine>

## Interview prep
### 30-second pitch
### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
### Things to show live
### Weak spots to be ready for
```

Fields that come from the registry and are not repeated here: category, order, accent_color, header_style, featured, related_project.
