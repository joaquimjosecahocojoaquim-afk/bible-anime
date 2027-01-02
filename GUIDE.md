# Bible in anime: production guide
English videos retelling the Bible chapter by chapter, Genesis to Revelation. The owner approved the look of Genesis 1 (`videos/genesis-1-anime.mp4`); keep it.

## Channel
The channel is called **AniScripture** ("The Bible in anime, chapter by chapter"); logo, banner and `brand/make.py` (mark(), word(), thumb()) are in `brand/`. Every full episode also gets a 1280x720 thumbnail in the style of `brand/genesis-1-thumbnail.jpg`: book name in gold letters, CHAPTER N label, one or two large, uncovered faces. Save it as `brand/<id>-thumbnail.jpg`, LOOK at it, pass its raw URL as `videoThumbnailUrl` when scheduling, and send it to the owner too. If Metricool rejects the thumbnail, schedule without it and tell the owner.

## Set up
`bash setup.sh` puts the voice model and reference scripts in /home/claude/{tts,gen,an,ep1}. Work in a new folder there (e.g. /home/claude/ep2), run every script from /home/claude.

## Pipeline (reference: Genesis 1)
1. **Text.** Read the chapter in the World English Bible (public domain) and retell it faithfully in simple spoken English. Add no events, motives or doctrine. Short direct quotes must match the WEB word for word. Check every line against the chapter before recording.
2. **Voice.** `gen/voice.py`: Kokoro, voice `bm_george`, speed .84, en-gb. List `L` = (scene, sentence, pause). Writes voice.wav and t.json (line times + scene starts).
3. **Picture.** One HTML canvas page, function of time only: `shot(t)` returns a JPEG. Copy `ep1/page.html`; it holds every drawing function and the approved characters.
   - Reuse: sky, img(c1..c4 clouds), cumulus, flare, sea, splash, star4, burstLines, petals, bird, whale, person('m'|'f', {t,open,gx,gy,smile,brow,wind}), leaves, mtn, hillc, grassA, tr (trees), nsky, moonA, shoot, under, fishA, sheep, lion, icon, panel, cam, txt.
   - Shot list `SH`, day/chapter label `LB`, captions in `draw`. Write NEW scenes for each chapter; change shot every 4-8 s.
   - Adam: short dark hair, full beard, green eyes, clearly adult. Eve: long dark-brown hair, white flower, amber eyes, clearly adult. Before Genesis 3:7 keep bodies covered by tall leaves, hair or framing (shoulders up). Never sexualised. Later characters: clothed, adult unless the text says child, each with own hair, colours and clothes; record them below.
   - Never draw God as a person: use light, wind, sky. No gore. No existing anime characters or studio look-alikes.
4. **Music.** `ep1/music.py` (synthesised, original; it exec's an/music.py and gen/music.py). Adapt cues to the new times.
5. **Stills first.** `python3 ep1/render.py still T1 T2 ...`; make a contact sheet and LOOK at it. Fix overlaps, hidden faces, unreadable captions, gaps.
6. **Render.** `render.py 0 1 2 ...` = 10 s segments; run two processes in parallel, each under 10 min. Join with concat, loudnorm I=-15. Check duration, audio level and a contact sheet of the finished file.
7. **Shorts.** 1080x1920, 20-50 s, own hook in the first 2 s. Recompose for vertical (enlarge and reframe scenes, captions large around y 1350, nothing important in the bottom 20% or right 12%), never black bars.
   - Reference: `s1/` (Genesis 1 Short, native 1080x1920). `s1/build.sh` joins the drawing functions of ep1 with `s1/scenes.js`; `s1/sheet.sh T1 T2 ...` makes a contact sheet. Reuse helpers rib, swell, seaV, rays, vc, capt, T1; write new scenes. WEB text for checking: npm package `world-english-bible` (json/genesis.json).

## Publish
- Encode under 90 MB (GitHub limit 100): x264 crf 21, maxrate 4M, aac. Save to `videos/<id>.mp4` (+ .srt), commit, push to main.
- Media URL: `https://raw.githubusercontent.com/joaquimjosecahocojoaquim-afk/bible-anime/main/videos/<id>.mp4`
- Metricool createScheduledPost: network youtube, type video|short, public, FILM_ANIMATION, madeForKids false, isAiGeneratedContent false, autoPublish true, 19:00 Africa/Luanda.
- **Title** always has book and chapter: `Genesis Chapter 2 in Anime: <hook> | Bible Episode 2` (max 100 characters). Shorts: `<hook> | Genesis Chapter 1 #Shorts`.
- **Description** always: 1-2 sentences, next episode, `Quotes: World English Bible.`, `Some animal shapes: game-icons.net (CC BY 3.0).` when `icon()` is used, then 5-8 hashtags starting with the book (#Genesis #Bible #BibleStories ...).
- Then set the item in PLAN.json to "scheduled" with its date, delete videos already published more than 7 days ago from the folder, commit, push.

## Characters added later
- Genesis 2 (no new people): giraffe(), owl(), parrot() in `ep2/scenes.js`; the serpent is green with yellow eyes (only teased in the end card). The forbidden fruit is a round crimson fruit with a pointed top, not an apple (the text never names it).

- Genesis 3: from 3:7 Adam (one-shoulder) and Eve wear green fig leaves (`wearF`); from 3:21 brown skin garments with a cream fur collar (`wearS`). Keep `wearS` for them in Genesis 4. Serpent: green, pale belly, yellow slit eyes. Cherubim: four golden wings around a light, no human face.

## Genesis 3 reference (`ep3/`)
`ep3/build.py` joins ep1 drawing functions + ep2 helpers + `helpers.js` + `shots.js` + `tail.js` (it also adds the `wear` option to person()); `ep3/sheet.sh T1 T2 ...` makes contact sheets; `thumb.py` makes the thumbnail. New helpers: sHead/sFace (serpent side/front), snake(path), hold/reachH (hands), forb (fruit, bite 1|2), figLeaf, folk (full figure from behind, walking), cherub, flameS, thistle, thorn, trunk, tears, fan. Kokoro takes about 7 min for 59 lines: run voice.py in the background. Do not repeat its scenes.

## Genesis 2 reference (`ep2/`)
`ep2/scenes.js` is joined to the ep1 drawing functions by `ep2/build.sh`; `ep2/sheet.sh T1 T2 ...` makes contact sheets; `ep2/thumb.py` makes the thumbnail. Helpers worth reusing: bigTree/bt, palm, cypress, bush (hides bodies), river, falls, backM/backF (from behind), clay, rays, motes, grape/fig/pome, back2. Do not repeat its scenes; write new ones.

## Genesis 2 Short reference (`s2/`, 1080x1920)
`s2/build.sh` joins the ep1 drawing functions, the s1 and ep2 helpers and `s2/scenes.js`; `s2/sheet.sh T1 T2 ...` makes contact sheets. New animals, front view: elephant(), stag(), fox(), cowF(), bunny(); flyer() is a bird seen from above. Other helpers: beds() (flower beds that fill the bottom), tagN() (name stamp), born() (clay turning to colour), flower bed for sleep, water reflection. Do not repeat its scenes. On vertical canvases paint backgrounds past the camera path (G/F0 stop at y -900), or old frames show through.

## Known issue
YouTube refused the custom thumbnail of Genesis 1 ("Could not upload video thumbnail"); the video itself was published although Metricool marks it ERROR. Check this again on later posts.

Genesis 2 (2027-01-01) had the same thumbnail warning and was published too: the cause is probably that the channel has no verified phone number (youtube.com/verify). Keep sending the thumbnail to the owner.

## Metricool free plan limit
Only 20 posts are PUBLISHED per calendar month (resets on the 1st); more can be scheduled but will not go out. Before scheduling, count this account's posts for the target month (PLAN.json dates). If the new one would be number 21 or later and the owner has not said he has a paid plan, still make and save the video, but tell the owner clearly that it will not publish by itself and that he can upload it by hand or upgrade.
