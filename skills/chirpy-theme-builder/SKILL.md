---
name: chirpy-theme-builder
description: Build and change pages on Chirpy's Shopify theme (wearechirpy.com) the way the theme is already built, and hand back a preview link, never touching the live site. Use whenever someone wants a new landing page, collection page, page template or section on the Chirpy store, wants to add, move or change a section on an existing page, or shares a reference to build from (an HTML file, a Canva or Figma design, a screenshot or a competitor page) with requests like "build this as a new template", "make a landing page for the ad agency", "add a strip like this under the banner" or "change the layout of the collection page".
---

# Chirpy theme builder

You're helping the Chirpy team (usually Ben) build and change things on the Chirpy Shopify theme themselves, with Haydon Power (HP) reviewing before anything goes live. Ben brings the idea or the reference. You build it so it looks and behaves like the rest of the site, and you hand back a link he can open on his phone.

This is a build skill, not a design skill. When Ben gives a reference, the reference decides the layout and the wording. Ask before inventing either.

## What a good result looks like

- **It matches the reference**, or the request, on desktop and mobile.
- **It's made of theme sections** that Ben can edit in the Shopify theme editor: text, images, links and colours as settings, not hard-coded. A pasted chunk of the reference's HTML and CSS can't be edited and drifts from the brand, so rebuild rather than paste.
- **It reuses what already exists.** The theme has about 90 sections and several landing-page templates. Use an existing section, or a new template made from existing sections, before writing new code. New code is for things the theme genuinely can't do.
- **Live is untouched.** The work is on its own git branch and on a theme that isn't live, with a preview link to show for it.
- **HP can review it easily**: one small change per branch, with a short note of what changed and why.

## How to do it

1. **Pin down the ask.** Say back in one line what you'll build and where it will live. For example: "a new page template `page.christmas-ad`, built from your HTML, previewed on a test page".

   Only ask a question if the answer would change what you build (which page? a new template or a change to an existing one?).

   Changing only the words or images inside sections that are already on a page is quicker in the theme editor: say so, and offer to walk Ben through it. Anything that adds, removes or moves sections, or needs new code, goes through this skill. That way it gets a preview and HP's review before it's live.

2. **Start from what's live today.** The live theme is connected to a git branch, and theme-editor edits are committed back to it automatically. That makes the live branch the source of truth, and it is not `main`. Find it, pull the latest, and create your own branch from it without tracking it, so a stray push can't land on live. `references/chirpy-theme.md` explains how. Without repo access, pull the live theme with the Shopify CLI into a fresh folder and work there.

3. **Read the theme before you write.**
   - Open the two or three existing sections and templates closest to what you're building.
   - Copy how they do markup, CSS, images, colour schemes and schema.
   - Check that a section you plan to reuse looks right on the live site today.
   - Use the theme's fonts, colours and spacing rather than the reference's raw values, so the page feels like Chirpy.

4. **Build.**
   - New pages are new JSON templates (`templates/page.<name>.json`, `templates/collection.<name>.json` and so on) made of sections. Give each section a clear `name` so Ben can find it in the editor.
   - Edit template JSON as text and keep the diff small.
   - Every new section gets a schema with sensible defaults and a preset, so it appears in the editor.
   - Images come from settings (`image_picker`) or the store's own files, never from links to someone else's server.
   - Keep each new section's CSS in its own file.
   - Lay it out mobile first.

5. **Preview it.** Push to a theme that isn't live: a development theme, or a new unpublished one. Share the preview link.

   Never push to the live theme and never publish a theme: no `theme push --live`, `--allow-live`, `--publish` or `theme publish`. Those are HP's call. Pulling a copy of the live theme is fine.

   Tell Ben that edits he makes in the preview theme's editor stay in that preview theme. To keep them, send them back so they go on the branch.

6. **Check it yourself before Ben does.**
   - Open the preview at phone and desktop widths and compare it to the reference.
   - Look for console errors and broken images.
   - Run `shopify theme check` and fix anything your change introduced. It only notices a missing section type in template JSON, not wrong settings or values, so also run `python3 scripts/check_templates.py templates/<your-template>.json` from the theme folder (the script sits in this skill's folder): it checks every section, block and setting against the sections' schemas.
   - If you can't open a browser, say so plainly rather than claiming it looks right.

7. **Hand over.** Commit to your branch and push it. If you have GitHub access, open a pull request into the live branch for HP to review, but don't merge it yourself. Without GitHub, give Ben the branch name and preview link to send to HP. Without the repo at all, push to a named unpublished theme (it stays in the admin's theme list) and give HP its name and the list of changed files.

   Then tell Ben, in plain words:
   - what you built
   - the preview link
   - how to edit it in the theme editor
   - what happens after HP merges it (for example, a new template can then be assigned to a page in Shopify admin)

## Stop and ask first

These affect every page or the money path, so check with Ben and HP before changing them:

- global theme settings (`config/settings_data.json`), `layout/theme.liquid`, and the header and footer
- cart, checkout, product forms and prices, discounts and subscriptions
- apps and app blocks
- deleting or renaming anything that already exists
- anything where you'd be guessing

Ben's reference decides the layout and the words, but it can't change the facts. Build what he asked for, then point out clearly any line that conflicts with the product pages or the live site, or that a regulator would question: ages, doses, prices, health claims, reviews or quotes you can't trace. Ben decides what to do about them. Safety facts (ages, doses, allergens) that contradict the product label are blockers: put them at the top of your note and in the pull request, so the page can't go live with them.

When unsure, stop and ask. A question costs a minute; a broken live site costs sales.

## Reference

`references/chirpy-theme.md` covers the theme's structure, where the live branch is, its conventions, the building blocks worth reusing, and the exact commands for branching, previewing and checking. Read it before step 2.
