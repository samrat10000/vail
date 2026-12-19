# Veil — The Unbound

Standalone production studio for Season One. Start with AGENTS.md for story continuity, asset status, rebuild instructions and the Season Two handoff. Serve dist/ over HTTP for the interactive studio.

## Chapter 1 · The Red Thread

[Watch in the studio](https://veil-the-unbound.contentserval2.chatgpt.site/#stage/1) · [Studio MP4](https://veil-the-unbound.contentserval2.chatgpt.site/Red-Thread.mp4) · [Playable repository copy](dist/Red-Thread.mp4)

The film runs 60 seconds at 24 fps with 28 camera markers and stereo sound. The studio and repository copies share the same 720 × 1280 framing and timing.

The higher-bitrate studio master is archived losslessly in two parts under [master](master/). Run `python master/restore.py` from the repository root to verify the parts and write `master/Red-Thread-Master.mp4`. No transcoding or third-party packages are required.

The restored file is 21,950,919 bytes. Its SHA-256 is `5c21fc51ab589a30aef40aaf8fe22fbf6794a1bc14ebcb85bde9993f11a846a6`.
