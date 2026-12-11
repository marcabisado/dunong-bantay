# AI Check Worker

`ai-check.js` is the small Cloudflare Worker behind the AI Video Checker's automatic rating.
The page (`ai-video/app.js`, `AI_API`) calls `https://ai-check.dunong.org/check?url=<video link>`.

It returns the video's title, channel and thumbnail (YouTube and TikTok), Sightengine's AI score for the
thumbnail (`ai.score`, 0 to 1), and YouTube's "altered or synthetic content" flag when `YT_API_KEY` is set.
Each video's result is cached for 30 days, so one video uses one Sightengine operation no matter how many
people check it. Facebook videos have no thumbnail, so they get no score.

## Setup (Cloudflare dashboard)

1. Workers & Pages → Create → Worker, name it `ai-check`, deploy, then **Edit code**: paste `ai-check.js` and deploy.
2. Settings → Variables and Secrets: add secrets `SE_USER` and `SE_SECRET` (from the Sightengine dashboard).
   Optional: `YT_API_KEY` (YouTube Data API v3 key) for YouTube's own AI flag.
3. Settings → Domains & Routes → Add → Custom domain: `ai-check.dunong.org`.
4. Test: `https://ai-check.dunong.org/check?url=https://youtu.be/dQw4w9WgXcQ` should return JSON with `"ai":{"score":…}`.

If the Worker is down or Sightengine's limit is reached, the checker keeps working with the caption scan and the 4 questions.
