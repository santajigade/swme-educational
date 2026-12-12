# Daily run: 4 new Educational guides for swme.ae

Santaji authorised on 15 November 2026 that 4 guides are written and published every
morning without his approval. Work unattended. Quality first: publish fewer rather than
publish something wrong.

**Santaji, 9 December 2026:** the content quality rules in docs/ARTICLE-TEMPLATE.md apply from
10 December 2026. They override any older wording in the scheduled task prompt: guides are
1,000 to 1,300 words (not 1,625), there is no fixed template, and takeaways, TOC, infographic,
Did you know and FAQ are optional (FAQ only for real follow up questions).

**Santaji, 12 December 2026 (applies from 13 December 2026, overrides every older length rule):**
guides are 1,000 to 1,500 words. The extra length comes from more researched depth (another worked
example, a table, an installation or troubleshooting section), never from padding or repetition.
The 11 December rules on short paragraphs and sections still apply.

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

## Setup
1. Clone this repo, set git user "SWME Educational" and email santajigade@users.noreply.github.com.
2. `pip install --break-system-packages requests beautifulsoup4 pillow` if missing.
   rsvg-convert is used to check SVG diagrams (apt or `pip install cairosvg` as fallback).
3. Read docs/ARTICLE-TEMPLATE.md, docs/LINKS.md, docs/TOPIC-QUEUE.md and two existing
   sources in tools/content/ (for example how-an-rtd-works.py and types-of-industrial-valves.py).

## Steps
1. **Pick 4 topics** from docs/TOPIC-QUEUE.md: the first unchecked topic in 4 different
   categories, rotating so categories that were used least recently go first.
   Skip any topic already covered by a published guide or an SWME blog post in docs/LINKS.md.
   If fewer than 12 unchecked topics remain, add 12 new ones (2 per category) with real
   search demand, checked with WebSearch.
2. **Research** each topic with WebSearch and WebFetch. Every number, standard and rule must
   come from a reliable source you read. Never invent figures.
3. **Write** tools/content/<slug>.py for each topic, following docs/ARTICLE-TEMPLATE.md
   (content quality rules from Santaji, 9 December 2026; they replace the old fixed template):
   * First run `python tools/recent_headings.py 6` and choose a shape for each guide
     (explainer, deep analysis, Q and A, timeline, comparison, data led, or a story that ends on
     what to do) that differs from those 6 guides and from the other guides of the day. No two
     guides in one run share the same section order. Vary the number of H2 sections (4 to 7, see the 11 December rule),
     heading style (statements, questions, names), intro length, where the table sits (not always
     first) and the ending (advice, decision table, FAQ, outlook or checklist, rotating).
   * META: category, title, keyword, subtitle, meta_title (max 60), meta_description (max 160),
     summary, card_title, author "SWME Technical Staff", published = today (IST, YYYY-MM-DD),
     status "published", sort_order (next number in that category), thumbnail, and an
     infographic only if the guide uses one.
   * Infographic (optional): when used, pick a layout that differs from the other guides in the
     same category (steps, grid, flow, compare or levels) and from the other guides of the day.
   * BODY: intro (bold keyword, SWME product link) and the sections of the chosen shape, built
     from the toolbox in docs/ARTICLE-TEMPLATE.md. Takeaways and FAQ are mandatory (11 December rule); TOC, Did you know, checklist,
     mistakes and twocol are optional and should vary. At least one visual that carries
     real information: a technically correct SVG diagram or chart, or a table from sourced data.
   * No thin content: every guide adds original value (practical steps, our own analysis, worked
     examples, a chart or table from real data), never just a restated source.
   * 1,000 to 1,500 words (Santaji, 12 December 2026; replaces 1,000 to 1,300), all from sources
     read in this run, never padding or repetition. 10 or more links (SWME product pages, existing
     guides and blog posts, then instrumentationblog.in, zentacalculator.com, zentaengineering.com
     from docs/LINKS.md), keyword in an H2, plain professional tone, no em or en dashes and no
     hyphenated words in visible text (also inside SVG text), use "&amp;" for "&".
   * Publish fewer rather than weaker: if a topic cannot reach 1,000 words of real, sourced
     content, skip it (or take the next topic in that category).
   * **Link wording** (Santaji's instruction, 21 November 2026): no paragraph that only lists links.
     Put each link in the section it supports, in a sentence that says what the reader gets from it
     in the article's own terms. Calculator links say what you work out with them (for example
     "The Pt100 resistance calculator shows the resistance at your setpoint, which helps when you
     test the switch with a resistance simulator."). Never name "Instrumentation Blog" (or the site
     name of any external source) in visible text: the anchor describes the topic instead (for
     example "temperature gauge calibration steps").
   * **Embedded Zenta calculator** (Santaji's instruction, 21 November 2026; zentacalculator.com is free
     to embed): when a zentacalculator.com calculator matches the guide's topic 100% (for example
     rotameter-correction in a rotameter guide, pt100-resistance in a Pt100 guide), embed it in the
     section it supports. At most one embed per guide; if the match is only partial, use a normal text
     link instead. Use the site's own embed format (iframe src = /embed/<category>/<slug>/), but leave
     out its auto resize <script>: the swme.ae editor strips scripts and publish.py rejects them.
     Add it to BODY as raw HTML, for example:
     `'<div class="my-4"><iframe src="https://zentacalculator.com/embed/engineering/rotameter-correction/" title="Rotameter Correction Calculator" width="100%" height="640" loading="lazy" style="border:1px solid #e2e5ee;border-radius:12px;max-width:720px;"></iframe>'`
     `'<p>' + ext_nf("https://zentacalculator.com/engineering/rotameter-correction/", "Rotameter Correction Calculator") + ' by ' + ext_nf("https://zentacalculator.com/", "Zenta Calculator") + '</p></div>'`
     The two credit links under the iframe use `ext_nf` (rel="nofollow noopener"), following Google's widget
     link policy (Santaji, 12 December 2026). Other zentacalculator.com links in the text stay normal `ext` links.
     Copy the calculator's exact title from its page. The sentence before the embed says what the reader
     works out with it. The links count toward the 10 links; the iframe does not. Never use iframe srcdoc.
   * Link each new guide to 1 or 2 related existing guides (URL = /<slug>).
   * **Humanize the writing** (Santaji's instruction, 19 November 2026, applies from 20 November 2026):
     after drafting each guide, invoke the Skill tool with `humanize-writing:humanize-writing` and run
     every piece of visible prose through it (intro, paragraphs, rows, table cells, Did you know,
     checklist, mistakes, FAQ, infographic text). Keep every fact, number, source attribution, link,
     focus keyword and the chosen structure unchanged, and keep all writing rules above (no em or en
     dashes, no hyphenated words, keyword count). Then rebuild and validate again in step 4.
4. **Build and check**
   * `python tools/build_article.py <slug> ...`
   * `python tools/make_card_images.py --missing`
   * `python scripts/publish.py --validate` must pass.
   * Render every new SVG with rsvg-convert and look at it with the Read tool. Fix overlaps,
     clipped text or wrong technical content. Look at the last frame of every new infographic.gif
     and at every new thumbnail.webp.
   * Check that the slug is not used on swme.ae: WebFetch https://swme.ae/<slug> must not
     return a real page. If it exists, change the slug.
     If swme.ae cannot be fetched from the session, search for the slug instead, and after
     publishing confirm the job log says "create article" (not "update") for each new guide.
5. **Publish**: tick the topics in docs/TOPIC-QUEUE.md (move them to "Published" with today's
   date), commit everything (end the message with the attribution lines), `git pull --rebase`,
   `git push origin main`. The push starts the GitHub Actions workflow "Publish to swme.ae
   Educational", which publishes through the self hosted runner on Santaji's PC.
6. **Confirm**: dispatching is automatic. Check the newest run with
   `gh api repos/santajigade/swme-educational/actions/runs?per_page=1` and its jobs every
   60 seconds for up to 15 minutes. The publish log must end with "0 failed".
   * If the publish job stays "queued", the PC runner is offline. Nothing is lost: every publish
     run, and a catch up check every 3 hours, publishes all guides that are not yet live as soon
     as the PC is on and run.cmd is running. Say so in the report.
   * If it fails, read the job log and report the error. Never force anything on the live site.

## Report (one short SendUserMessage)
Titles with live URLs (https://swme.ae/<slug>), anything skipped and why, publish status,
how many topics are left in the queue, and a reminder to request indexing in Search Console.
