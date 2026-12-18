# Getting the post onto the site

- **Store:** `weare-chirpy.myshopify.com`
- **Blog:** "A Headucation" (handle `a-headucation`)
- **Template:** `headucation`. If that doesn't exist yet, use `audio`. Never use the default template.
- **Visibility:** new posts are always hidden. Ben publishes.

## Two quick checks first (no store access needed)

**Is it already on the blog?** Look for the headline in the blog's article list:

```bash
curl -s https://wearechirpy.com/sitemap.xml        # lists the articles sitemap
curl -s https://wearechirpy.com/blogs/a-headucation.atom | grep -i "<title>"
```

With store access you can search by title instead (`articles(first: 5, query: "title:'…'")`). If the post exists, see "Updating a post that's already live" below.

**Does the `headucation` template exist on the live theme?** Open any post with `?view=headucation` added to its URL and look at the `<body>` class:

```bash
curl -s "https://wearechirpy.com/blogs/a-headucation/parental-burnout-is-real?view=headucation" | tr -d '\n' | grep -o '<body[^>]*>'
```

If the class includes `headucation`, the template exists. Otherwise use `audio`.

## Route 1: a Shopify connector

If you're connected to the store through a Shopify connector or app that can create blog posts, use it. Create the post in the A Headucation blog, hidden, with the template and the SEO pack. If the connector can't set something (the template, SEO fields or author, for example), create the post anyway and list what Ben still needs to set by hand.

## Route 2: Shopify CLI (Claude Code, Codex and other terminal agents)

1. Sign in once. It opens a browser for Ben to approve:
   ```bash
   shopify store auth --store weare-chirpy.myshopify.com --scopes read_content,write_content,read_metaobjects,read_metaobject_definitions
   ```

2. Find the blog's ID:
   ```bash
   shopify store execute --store weare-chirpy.myshopify.com \
     --query 'query { blogs(first: 10) { nodes { id handle title } } }'
   ```

3. Save the mutation as `create-post.graphql`:
   ```graphql
   mutation CreateDraftPost($article: ArticleCreateInput!) {
     articleCreate(article: $article) {
       article { id handle isPublished templateSuffix }
       userErrors { field message }
     }
   }
   ```

4. Save the variables as `post.json`. The values here are placeholders: use your own.
   ```json
   {
     "article": {
       "blogId": "gid://shopify/Blog/REPLACE",
       "title": "The email's headline",
       "handle": "short-readable-handle",
       "author": { "name": "The email's author" },
       "body": "<p>…</p>",
       "summary": "<p>One or two sentences for the blog listing.</p>",
       "tags": ["Emotional Balance", "Low Mood"],
       "isPublished": false,
       "templateSuffix": "headucation",
       "metafields": [
         { "namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": "SEO title, about 50 characters" },
         { "namespace": "global", "key": "description_tag", "type": "single_line_text_field", "value": "Meta description, 155 characters or fewer" }
       ]
     }
   }
   ```

5. Run it:
   ```bash
   shopify store execute --store weare-chirpy.myshopify.com \
     --query-file create-post.graphql --variable-file post.json --allow-mutations
   ```

If `userErrors` comes back non-empty, fix the field it names and run it again. A handle that's already taken is the usual one.

**The "by …" line** under the title comes from the `custom.author_name` metafield, which points to an entry in Chirpy's author list (a metaobject).

1. Find the list's definition:
   ```graphql
   query { metafieldDefinitions(first: 1, ownerType: ARTICLE, namespace: "custom", key: "author_name") { nodes { validations { name value } } } }
   ```
2. List its entries:
   ```graphql
   query Authors($id: ID!) { metaobjectDefinition(id: $id) { type metaobjects(first: 50) { nodes { id displayName } } } }
   ```
3. Add a metafield to the post with namespace `custom`, key `author_name`, type `metaobject_reference`, and the matching entry's `id` as its value.

If the author isn't in the list, leave it for Ben and say so.

**Featured image:** if you have a public URL for the original photo, add `"image": { "url": "…", "altText": "…" }`. Otherwise Ben adds the photo in the admin. Don't cut it out of the email screenshot, because it will look blurry.

## Route 3: Ben pastes it in (no store access)

Give Ben the body HTML in a file or one code block, then these steps:

1. In Shopify admin, go to **Content → Blog posts → Add blog post**.
2. Type the **Title**. In the content box, click **Show HTML** (the `<>` button) and paste the HTML.
3. Paste the **Excerpt**.
4. Under **Search engine listing**, click **Edit** and add the page title, meta description and URL handle.
5. In the right-hand column:
   - set **Visibility** to **Hidden**
   - set **Blog** to **A Headucation**
   - set the **Tags**
   - add the featured **Image** and its alt text
   - set **Theme template** to **headucation** (or **audio** if headucation isn't there yet)
6. Under **Metafields**, set **Author name** to the email's author.
7. Click **Save**. When it looks right, set Visibility to **Visible**.

## Updating a post that's already live

Check with Ben first: saving a visible post changes the live page straight away.

To move an existing post onto the shared template:
1. Put the full text into the post's content box (Show HTML, then paste).
2. Set **Theme template** to **headucation**.
3. Check the post, then save.

After that, the post's old per-post template isn't used any more, and Haydon Power can tidy it up later. The same steps work through Route 1 or 2: use `articleUpdate` with the post's `id`.
