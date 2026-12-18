# Chirpy skills

Two skills for Chirpy's Shopify store (wearechirpy.com), made by [Haydon Power](https://haydonpower.co.uk). They work in Claude, Codex and most other AI assistants that support skills.

| Skill | What it does | Say something like |
|---|---|---|
| **chirpy-email-to-blog** | Turns the weekly *A Headucation* email into a blog post, as real text Google can read, and saves it as a hidden draft for you to check and publish. | "Here's this week's Headucation email, put it on the blog" (attach the PNG or PDF) |
| **chirpy-theme-builder** | Builds new pages, templates and sections on the Chirpy theme from your reference or idea, and gives you a preview link. It never touches the live site. | "Build this as a new landing page template" (attach the HTML or design) |

You don't need to type the skill's name. Describe what you want and the assistant picks the right skill.

---

## Install

Pick the app you use.

### Claude desktop app or claude.ai

1. Open **Customize → Plugins** (in the desktop app, **Plugins** in the sidebar).
2. Click **Add → Add marketplace** and enter `HaydonPowerShopify/chirpy-skills`.
3. Install the **chirpy** plugin.

Alternatively, download `chirpy-skills.zip` from the [latest release](https://github.com/HaydonPowerShopify/chirpy-skills/releases/latest) and use **Add → Upload plugin**.

Skills need **code execution** switched on: **Settings → Capabilities**.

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

**chirpy-email-to-blog** works anywhere. It saves the post as a hidden draft when the assistant can reach your store, through the Shopify connector in Claude or the Shopify CLI in Claude Code or Codex. Without store access, it gives you the text ready to paste into **Shopify admin → Content → Blog posts**, with step-by-step instructions.

**chirpy-theme-builder** needs an assistant that can work with files on your computer (Claude Code or Codex), plus:

- access to the Chirpy theme on GitHub (Haydon Power will add you)
- the [Shopify CLI](https://shopify.dev/docs/api/shopify-cli), signed in to the Chirpy store

Ask Haydon Power if you'd like a hand with the first setup.

---

## How they keep the site safe

- Blog posts are saved **hidden**. You publish them when you're happy.
- Theme changes go on their **own copy of the theme**, with a preview link. Haydon Power reviews them before anything goes live.
- Neither skill publishes a theme or changes checkout, prices or apps.

Questions or ideas? Message Haydon Power.
