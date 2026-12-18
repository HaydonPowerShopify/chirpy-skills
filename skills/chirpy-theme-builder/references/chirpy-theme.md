# The Chirpy theme: what you need to know

## The basics

- **Store:** `weare-chirpy.myshopify.com`. The public site is wearechirpy.com.
- **Theme:** Sleek (v1.9.1), heavily customised by Haydon Power.
- **Code:** GitHub `HaydonPowerShopify/chirpy`, a private repo. Ask HP for access if you don't have it.

## Which branch is live (it isn't `main`)

The live theme is connected to one git branch, and every theme-editor save is committed back to that branch by `shopify[bot]`. To find which branch it is, read the theme name from any page on the site:

```bash
curl -s https://wearechirpy.com | grep -o 'Shopify.theme = {[^}]*}'
# → {"name":"chirpy\/<live-branch>", ... "role":"main"}   (the slash prints as \/)
```

It's usually a feature branch rather than `main`, and it changes whenever HP switches the live theme, so check every time.

Start each change from the latest live branch, on a branch of its own:

```bash
git fetch origin
git switch --no-track -c ben/<short-name> origin/<live-branch>
git push -u origin ben/<short-name>   # first push: your branch, never the live one
```

`--no-track` matters: with tracking set, git's own hints (and some git settings) point a push at the live branch.

**No repo access?** Pull the live theme into a new folder and track your changes there:

```bash
shopify theme pull --live --store weare-chirpy.myshopify.com --path ./chirpy-live
cd chirpy-live && git init && git add -A && git commit -m "Live theme snapshot"
```

## Previewing without touching live

Use a hidden development theme. It's reused for the same context name and cleans itself up after a week of not being used:

```bash
shopify theme push --development --development-context ben-<short-name> \
  --store weare-chirpy.myshopify.com --json
```

For a review that has to last longer, create a named unpublished theme. It appears under Online Store → Themes and counts towards the 20-theme limit, so delete it once the change is merged.

```bash
shopify theme push --unpublished --theme "Ben – <short-name>" --store weare-chirpy.myshopify.com --json
# later pushes to the same theme: use its ID, or every push creates another theme
shopify theme push --theme <id> --store weare-chirpy.myshopify.com
```

The push output (`--json`) includes the theme ID plus a ready-made `preview_url` and `editor_url`. Useful links:

- **Preview:** `https://wearechirpy.com/<path>?preview_theme_id=<id>`
- **Preview a new template before any page uses it:** add `view=<template-suffix>` to a page of the same type, e.g. `https://wearechirpy.com/pages/faqs?view=christmas-ad&preview_theme_id=<id>`. This works for page, product, collection and article templates.
- **Theme editor:** `https://admin.shopify.com/store/weare-chirpy/themes/<id>/editor`

Never push to live or publish: no `theme push --live`, `--allow-live`, `--publish` or `shopify theme publish`. Pulling from live (as above) is fine.

## Checking

- `shopify theme check`. The theme already has some warnings, so fix only the new ones your change adds.
- Theme check only notices a missing section type in template JSON. It doesn't check settings, blocks or values. For every section in your template, open that section's `{% schema %}` and confirm:
  - the section `type` and every block `type` exist
  - every setting `id` exists
  - select values are among the listed options
  - numbers fall within the min and max
  - colour schemes exist

  The skill's `scripts/check_templates.py` does all of this:

  ```bash
  python3 <skill-folder>/scripts/check_templates.py templates/page.my-page.json
  ```
- Look at the preview at phone width (about 390px) and desktop width (about 1440px), and check the browser console.

## How sections are built here (copy this)

HP's recent sections follow this shape:

```liquid
{%- comment -%} One line saying what this section is for. {%- endcomment -%}
{{ 'section-my-thing.css' | asset_url | stylesheet_tag }}

<div id="section-{{ section.id }}"
  class="section section--padding my-thing"
  style="--section-padding-top: {{ section.settings.padding_top }}px; --section-padding-bottom: {{ section.settings.padding_bottom }}px;">
  <div class="page-width">
    <div class="my-thing__panel color-{{ section.settings.color_scheme }}">
      <h2 class="my-thing__heading {{ section.settings.heading_size }}">{{ section.settings.heading | escape }}</h2>
      <div class="my-thing__text rte">{{ section.settings.text }}</div>
      <a href="{{ section.settings.button_link }}" class="btn {{ section.settings.button_style }}">{{ section.settings.button_label | escape }}</a>
    </div>
  </div>
</div>

{% schema %}
{
  "name": "My thing",
  "tag": "section",
  "class": "section-my-thing",
  "disabled_on": { "groups": ["header", "footer", "custom.overlay"] },
  "settings": [ { "type": "color_scheme", "id": "color_scheme", "label": "Color scheme", "default": "scheme-1" } ],
  "presets": [ { "name": "My thing" } ]
}
{% endschema %}
```

- **Classes:** BEM style (`block__element`). Each section's CSS lives in `assets/section-<name>.css`.
- **Text:** plain text is `| escape`d. Rich text goes inside a `.rte` wrapper.
- **Images:** `image_picker` settings, rendered with `image_url` and `image_tag`, with `widths` and `sizes` like the neighbouring sections. Lazy-load everything except the first section on the page.
- **Animation:** wrap a block in `<motion-element data-motion="fade-up">` for the theme's own entrance effect, as other sections do.
- **Colour schemes:** always offer a `color_scheme` setting instead of hard-coding colours. The main ones are:

  | Scheme | Look |
  |---|---|
  | `scheme-1` | white with navy text |
  | `scheme-2` | yellow `#fcee00` with navy |
  | `scheme-3` | orange `#ff9150` with yellow text |
  | `scheme-7` | orange `#ff9150` with white text |
  | `scheme-6` | navy `#231e5a` with white |
  | `scheme-8` | teal `#3ce1d2` |
  | `scheme-11` | purple `#9055e0` |

  The full list is in `config/settings_data.json` (read it, don't edit it).
- **Fonts:** DM Sans for body text. Headings use the theme's heading font (Gibson, loaded in `custom-fonts.css`). Use the heading-size classes the theme already has (`h2`, `h3`, `hd1`…). Don't load new fonts.
- **Utility classes:** the theme has a few (`gap-4`, `md:flex-row`…). Use one only if you can find it in `assets/theme.css`.

## Building blocks worth reusing first

- **Landing-page style:** hero-banner, video-hero, slideshow, rich-text, image-with-text, image-with-text-overlay, highlight-text-with-image, layered-images-with-text, multicolumn, feature-list, ingredient-grid, testimonials, press, scrolling-promotion, faqs-section, collapsible-tabs, newsletter, countdown-timer, video-with-text, image-comparison.
- **Products and collections:** featured-collection, featured-product, products-showcase, featured-products-tab, collection-list, collections-showcase, bundle-products, product-feature-card.
- **Templates to copy from:**
  - landing pages: `templates/page.landing-headucation.json`, `page.landing-joy-journal.json`, `page.landing-mends.json`, `page.fearne-x-chirpy.json`
  - collections: `templates/collection.banner-*.json`

Avoid `custom-liquid` for anything Ben will want to edit later.

## Things that have caught people out

- `main` is behind the live branch. Building from `main` would undo months of live changes.
- Theme-editor saves land on the live branch at any time, so fetch just before you branch and again before you open the pull request. If the same template changed on live meanwhile (the homepage often does), rebase onto the latest live branch and keep both sets of changes.
- A template holds at most 25 sections. The homepage is close to that limit.
- Look at a section on the live site before reusing it, and tell HP about anything that looks off rather than changing it inside an unrelated change.
- New templates don't appear on a page until they're assigned: Shopify admin → the page, product or collection → Theme template. Assign them to a hidden test page first.
- There are about 50 older `article.*.json` templates, most made for a single blog post. Don't add more: blog posts now share the `headucation` template (see the chirpy-email-to-blog skill).
