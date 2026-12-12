# SWME Educational: article rules

Originally approved on 15 November 2026 (sample: what-is-a-pressure-transmitter).
On 9 December 2026 Santaji replaced the fixed template with the content quality rules
below. They apply to every article from 10 December 2026. There is no fixed section
set or section order any more: the components further down are a toolbox, not a checklist.

## Update from Santaji, 12 December 2026
**Santaji, 12 December 2026 (applies from 13 December 2026, overrides every older length rule):**
guides are 1,000 to 1,500 words. The extra length comes from more researched depth (another worked
example, a table, an installation or troubleshooting section), never from padding or repetition.
The 11 December rules on short paragraphs and sections still apply.

## Update from Santaji, 11 December 2026
**Santaji, 11 December 2026 (applies from 12 December 2026, overrides the 9 December wording where
they differ):**
* Every guide starts with a `takeaways` box (3 to 5 points) and ends with a `faq` (3 to 5 real questions
  the body does not already answer). Both are mandatory.
* No big paragraphs. A paragraph is at most 3 sentences and about 60 words. Break long sections into
  short H3 subsections, `rows`, tables or lists instead of one dense block.
* Short sections: 4 to 7 H2 sections, each about 200 words or less, with H3 subsections where a section
  has more than one point.
* Rotation still applies to everything between the takeaways and the FAQ (shape, heading style, table
  position, the block before the FAQ).
* Run `python tools/check_style.py <slug> ...` before building the final version; it must print OK.

## Content quality rules (Santaji, 9 December 2026)
1. **Rotate structure.** Never use one fixed template. Before writing, run
   `python tools/recent_headings.py 6` to see the H2 headings and block order of the last 6
   published guides, then pick a different shape for each new guide: explainer, deep analysis,
   Q and A, timeline, comparison, data led, or a story that ends on what to do.
   No two guides in one run share the same section order.
2. **Vary every time:** number of H2 sections (2 to 6), heading style (statements, questions,
   names), intro length, where the table sits (not always first), and how the guide ends
   (advice, decision table, FAQ, outlook or checklist, rotating).
3. **FAQ only when readers have real follow up questions the body does not answer.**
   Most guides have none.
4. **No thin content.** Every guide adds original value: practical steps, our own analysis,
   worked examples, a chart or table from real data. Never just restate a source.
5. **Length 1,000 to 1,500 words** (Santaji, 12 December 2026; replaces 1,000 to 1,300), filled with facts from sources
   read in the run. Never pad or repeat.
6. Every fact, number and quote comes from a source opened in the run. Nothing invented.
7. **Publish fewer rather than weaker.** If good topics are short on a day, skip.
8. No em dash or en dash characters.

## Still required in every guide
* Focus keyword in at least one H2 to H4 and used naturally (publish.py checks the count).
* At least 10 links. Each link sits in the section it supports and its sentence says why the
  reader would click. No paragraphs made only of links. Never write "Instrumentation Blog" in
  visible text; describe the topic. External links favour instrumentationblog.in,
  zentacalculator.com and zentaengineering.com, then official sites.
* Intro links to the matching SWME product page.
* At least one visual that carries real information: a technically correct SVG diagram or
  chart, rendered and checked visually, or a table built from sourced data.
* No em or en dashes and no hyphenated words in visible text (also inside SVG text).
* Plain, professional tone for plant engineers and buyers, humanised with the
  humanize-writing skill.

## Toolbox (use only what fits the chosen shape)
Rendered by tools/build_article.py. None of these is mandatory; vary which appear and where.
* `takeaways` box, `toc` ("In this guide"): useful on long reference shapes, skip on short
  or story shapes.
* `rows` info rows (never <ul>/<li>, the site adds tick icons to list items).
* `{{infographic}}` animated GIF from meta.json (layouts: steps, grid, flow, compare, levels).
  Optional; when used, pick a layout that differs from the other guides in its category and
  from the other guides of the day. Leave `infographic` out of META when not used.
* `dyk` "Did you know?" box, `table`, `twocol` comparison boxes, `checklist` (numbered),
  `mistakes` (orange rows), `faq` (only under rule 3), `svg()` / `svg_chain()` diagrams,
  one embedded zentacalculator.com calculator when it matches the topic 100%.
* All text at normal article font size (no `small`).

## Added automatically by the publisher
1. No featured image on the article page (title shows in the site banner). Card images on listings stay.
2. Byline row: Written by SWME Technical Staff, reading time, Published on date.
3. Share bar: LinkedIn, Facebook, X, WhatsApp, Email.
4. Animated GIF infographic at `{{infographic}}` when the guide uses one.
5. Site banner "Need help selecting the right product?" appears below every page,
   so guides have no closing CTA paragraph.

## meta.json
title, slug, keyword, subtitle, meta_title (max 60), meta_description (max 160),
summary, card_title, author, published (YYYY-MM-DD), status, sort_order,
thumbnail, and optionally infographic {layout, title, alt, steps / columns / levels}.
