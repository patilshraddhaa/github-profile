# Maintaining my GitHub profile

This public repository is the source for the README shown on [my GitHub profile](https://github.com/patilshraddhaa).

- Edit `README.md` for the introduction and links.
- Replace `assets/starry-night.png` to change the banner.
- `scripts/refresh_metrics.py` refreshes contributions, commits and pull requests for the current calendar year. It uses GitHub's contribution counts and the workflow token's visibility. Private work may be excluded. A failed request stops the update and preserves the published version.
- Projects and activity use GitHub's native pinned repositories and contribution graph, below the profile README. Manage pins with **Customize your pins** on the profile. No duplicate project cards or activity charts are embedded.

The `patilshraddhaa/patilshraddhaa` repository is the required publishing destination for a GitHub profile README. Its **Sync profile** workflow checks out this repository, refreshes metrics and publishes the README and banner daily. Run it manually after editing this source repository for an immediate update. Its built-in token writes only to the profile repository; no personal access token is required.

## Artwork

`assets/starry-night.png` was generated with OpenAI's built-in image generation tool. Prompt: “Create a restrained Van Gogh inspired pixel art night landscape. Deep midnight navy, cobalt and muted teal swirling sky, small warm golden stars and a crescent moon, quiet rolling hills and a tiny distant village along the bottom. Crisp visible square pixels, carefully limited palette, subtle rhythmic swirls, no smooth gradients. Wide horizontal cinematic composition approximately 3:1, suitable as a shallow designer GitHub profile header. No text, signatures, logos, border or watermark.”
