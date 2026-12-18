---
name: chirpy-email-to-blog
description: Turn Chirpy's weekly "A Headucation" education email into a ready-to-publish post on the wearechirpy.com blog, as real text that Google can index. Use whenever someone shares the weekly email (a PNG, JPG or PDF export from Canva or Klaviyo, a screenshot, pasted text or a Klaviyo link) and wants it on the blog, or says things like "blog this week's email", "turn the newsletter into a post" or "add this Headucation issue to the site", even if they don't say "blog".
---

# Chirpy: weekly email to blog post

Each week Chirpy sends "A Headucation", an email for parents written by Chirpy's founders or by experts from the Chirpy Collective. This skill puts that same piece on the A Headucation blog at wearechirpy.com/blogs/a-headucation. The person asking is usually Ben at Chirpy.

## What a good result looks like

- **The email's words, as real text.** Headings, paragraphs and lists in HTML, never a picture of the email. This is what makes the post readable on a phone and indexable by Google.
- **Faithful.** Nothing added, nothing lost, nothing left over from another post. The writing is already good and already sounds like Chirpy. Your job is to carry it across, not to rewrite it.
- **Ready to publish.** SEO title, meta description, URL, excerpt, tags, author and image alt text are all filled in.
- **No theme work.** The text goes into the article body and the post uses the shared `headucation` article template. Nobody needs to create a new theme template each week.
- **Hidden until Chirpy says go.** A new post is saved hidden (as a draft). Ben reviews it and publishes it himself.

Why this matters: posts used to be hand-copied into a new theme template every week. That was slow and caused slips: text from the previous post left at the top, the wrong author in Google's data, and a "References" link pointing at another post's sources.

## How to do it

1. **Check it isn't already on the blog.** Posts sometimes go up under a different title, so match on the topic and a distinctive phrase, not just the headline (`references/publishing.md` shows where to look). If it's already there, lead with that when you reply to Ben and offer to update the live post instead. Preparing the clean text is still fine, since it changes nothing. If a different post covers much of the same ground, mention it in one line. The public blog can't show hidden drafts, so with no store access, mention that a hidden draft could exist. See "Updating a post that's already live" in `references/publishing.md`. Don't create a duplicate.

2. **Read the email carefully.** Transcribe every word in order. A long image export is easier to read in a few overlapping slices than in one go. Keep the structure: headline, any subheading, byline, headings, lists, bold, and any sign-off.

   Leave out the email furniture:
   - the "A Headucation" masthead
   - the "Welcome to your weekly deep dive…" intro
   - the issue number
   - buttons, product photos, the signature card, social links and the footer

3. **Shape it for the web, lightly.**
   - The headline becomes the post title, so don't repeat it in the body. A subheading under the headline stays as the post's opening line.
   - Use structure where the email has it: main headings become `<h2>`, smaller ones `<h3>`, lists stay lists. If the email is a letter with no headings, keep it as paragraphs rather than inventing any.
   - Fix obvious typos and punctuation slips, and list them for Ben. Keep the email's own spelling choices.
   - If you can't read a word or a number, mark it `[CHECK: …]` rather than guess.

4. **Add nothing that isn't in the email.** No new facts, figures, studies, quotes, product claims or health claims, and don't strengthen a claim ("may help" stays "may help"). Chirpy sells food supplements, and UK rules only allow approved health claims, so this is a legal point as well as an honesty one. If the email itself makes a strong claim (for example "safe and effective"), keep the wording but point it out to Ben.

5. **Apply the house touches** in `references/house-style.md`: who the author is, credentials when the email gives them, a References list if the email cites sources, Chirpy's own names kept exactly as written, and a plain text link where the email points to a product or page.

6. **Write the SEO pack:**
   - an SEO title of about 50 characters (the site adds " – Chirpy")
   - a meta description of 155 characters or fewer that names the author when it helps
   - a short URL handle that isn't already used
   - a one or two sentence excerpt
   - tags from the blog's existing list
   - a featured image and its alt text

   If the email has no suitable photo (just a headshot, say), ask Ben for one rather than using the headshot. The alt text can wait until he picks one.

7. **Put it on the site**, following `references/publishing.md`. Use whatever access you have: a Shopify connector, the Shopify CLI, or the Admin API. If you have none, give Ben paste-ready HTML and the short manual steps in that file. Save new posts hidden. Never touch the theme for a blog post.

8. **Check before you hand over.** Put your text next to the email and go section by section: is every heading and paragraph there, in order, with nothing extra?

   Then give Ben a short note. Put the HTML in a code block he can copy: a double-clicked `.html` file opens as a web page, and copying from that loses the formatting. The note covers:
   - where the post is
   - what you fixed
   - anything marked `[CHECK]`
   - anything he still needs to set himself

## If something is missing

- **The `headucation` template isn't on the theme yet.** `references/publishing.md` shows how to check. A new hidden draft can use the `audio` template for now, because it shows the article body. It doesn't show the product promo or the next/previous links, though, so switch the post to `headucation` before it goes live, and don't move a live post onto `audio`. Tell Ben, so Haydon Power can add the shared template. Never use the default article template: it shows old placeholder content and hides the post's own text.
- **The email is only partly readable** (cropped, blurry or cut off). Do what you can, mark the gaps, and ask Ben for the rest or the original Canva text.
- **The input isn't a Headucation email** (a promo or sale email, for example). Say so and check with Ben before going ahead. Those usually aren't blog posts.
