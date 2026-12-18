# Chirpy skills

Two skills for Chirpy's Shopify store (wearechirpy.com), made by [Haydon Power](https://haydonpower.co.uk). They work in Claude, Codex and most other AI assistants that support skills.

| Skill | What it does | Say something like |
|---|---|---|
| **chirpy-email-to-blog** | Turns the weekly *A Headucation* email into a blog post, as real text Google can read. You get it ready to paste in, or saved as a hidden draft if the assistant can reach your store. | "Here's this week's Headucation email, put it on the blog" (attach the PNG or PDF) |
| **chirpy-theme-builder** | Builds new pages, templates and sections on the Chirpy theme from your reference or idea, and gives you a preview link. It never touches the live site. | "Build this as a new landing page template" (attach the HTML or design) |

You don't need to type the skill's name. Describe what you want and the assistant picks the right skill.

---

## Install

Pick the app you use.

### Claude desktop app or claude.ai

1. Open **Customize → Plugins** (in the desktop app, **Plugins** in the sidebar).
2. Click **Add → Add marketplace** and enter `HaydonPowerShopify/chirpy-skills`.
3. Click **Add** next to the **chirpy** plugin.

Alternatively, download `chirpy-skills.zip` from the [latest release](https://github.com/HaydonPowerShopify/chirpy-skills/releases/latest) and use **Add → Upload plugin**.

Skills need **code execution** switched on: **Settings → Capabilities**. On a Team plan, your admin controls this.

### Claude Code

Type these in a Claude Code session:

```
/plugin marketplace add HaydonPowerShopify/chirpy-skills
/plugin install chirpy@chirpy-skills
```

To get updates later, run `/plugin marketplace update chirpy-skills`.

### Codex

Ask Codex:

```
$skill-installer install the skills from https://github.com/HaydonPowerShopify/chirpy-skills
```

Or copy the two folders inside `skills/` into `~/.agents/skills/` yourself.

### Cursor, Gemini CLI and other assistants

If you have Node.js 22.20 or newer, run this in a terminal:

```bash
npx skills add HaydonPowerShopify/chirpy-skills -g
```

---

## What each skill needs

**chirpy-email-to-blog** works anywhere. By default it gives you the post ready to paste into **Shopify admin → Content → Blog posts**, with step-by-step instructions. If the assistant can reach your store, through the Shopify CLI in Claude Code or Codex or a Shopify connection that can create blog posts, it saves the post as a hidden draft for you instead.

**chirpy-theme-builder** needs an assistant that can work with files on your computer (Claude Code or Codex). Haydon Power will do this one-time setup with you on a call:

1. Haydon Power gives your GitHub account access to the Chirpy theme.
2. Install [Claude Code](https://claude.com/claude-code) (or Codex), [Git](https://git-scm.com/downloads), [Python 3](https://www.python.org/downloads/) and the [Shopify CLI](https://shopify.dev/docs/api/shopify-cli).
3. Download the theme to your computer: `git clone https://github.com/HaydonPowerShopify/chirpy.git`
4. Sign the Shopify CLI in to the Chirpy store: `shopify theme list --store weare-chirpy.myshopify.com` (it opens a browser to approve).
5. Open Claude Code in the `chirpy` folder and install the skills as above.

After that, open Claude Code in the `chirpy` folder and describe what you want.

---

## How they keep the site safe

- Blog posts are saved **hidden**. You publish them when you're happy.
- Theme changes go on their **own copy of the theme**, with a preview link. Haydon Power reviews them before anything goes live.
- Neither skill publishes a theme or changes checkout, prices or apps.

Questions or ideas? Message Haydon Power.
