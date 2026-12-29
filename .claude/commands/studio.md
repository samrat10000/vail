---
description: Open Sam's posting tabs in Chrome (YouTube Studio, Instagram, Pinterest, ElevenLabs) and report which ones are logged in
---

Get the browser ready for posting work. If text follows the command, do that task once the tabs are ready: $ARGUMENTS

1. Load the Claude in Chrome tools in one ToolSearch call, then call `tabs_context_mcp` with `createIfEmpty: true`.
2. Compare the open tabs with this list. Open only the ones that are missing, each in its own new tab. Never load a page over a tab that is already open.

| Site | Address |
|---|---|
| YouTube Studio | https://studio.youtube.com/channel/UCotWgvAowSSHBEVpTOzYTIQ |
| Instagram | https://www.instagram.com/thenixsam_studio/ |
| Pinterest | https://www.pinterest.com/thenixsamstudio/ |
| ElevenLabs | https://elevenlabs.io/app |

3. Take one small screenshot of each and check that it is logged in to the right account.
4. Report in one short line per site: ready, or needs Sam to log in. Leave the tabs open.

Rules:
- If the Chrome extension does not answer, ask Sam to open Chrome in the profile that has the extension. Do not keep retrying.
- Sam logs in and types every password and code himself. Never ask for them.
- Opening tabs is not permission to post. Show Sam each post and wait for a yes before anything goes public, is changed or is deleted.
- Do not buy anything or generate paid voices without a yes.
- Channel text, picture and banner sources are in `social/youtube/`.
- Every post names the other two accounts: a YouTube post names Pinterest and Instagram, an Instagram post names YouTube and Pinterest, a pin names YouTube and Instagram.
- Research search words first, then fill every field the site offers (title, description, link, tags, alt text) before showing Sam the post.
