# setup

Goal: a filled in `youtube-studio/channel.md`. Every other command reads it.

If the file does not exist, copy `templates/channel.md` from this skill to `youtube-studio/channel.md` first.

Ask in at most two rounds, using the question tool when it is available. Skip anything the user already told you in this conversation.

Round 1, the required fields:
1. What is the channel about, in one sentence, and who is it for?
2. Format: stickman cartoon, faceless voiceover with stock or AI visuals, talking head, screen recording, or something else?
3. Language of the videos.
4. Target length (short under 60s, 8 to 12 min, 20 min or more).
5. Two to five channels to learn from (handles or links). Offer to find some with `yt_research.py search "<niche>"` if the user has none.

Round 2, only if the user is still engaged:
6. Own channel handle, if it exists yet.
7. Recurring character or host: name, look, personality. For cartoon channels this becomes the character block reused in every image prompt.
8. Tone words (three), and anything the channel must never do or say.
9. The goal of the channel: ad revenue, leads for a business, product sales. This sets the call to action.
10. Upload pace they can really sustain.

Write the answers into the file, replacing every `TODO`. Keep the user's own words where they gave them. Then confirm in two lines and suggest the next command: `/youtube competitor <first handle>`.
