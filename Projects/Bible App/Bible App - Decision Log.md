# Bible App - Decision Log

## Private site, like Taskflow
- **Date:** 2026-12-22
- **Decision:** the real app is a private site. This replaces my first idea of one Claude artifact.
- **Why:** NLT has to show inside the app, and an artifact can't load text from outside services.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current

## NLT is the default version
- **Date:** 2026-12-22
- **Decision:** the app opens in the New Living Translation, inside the app and not as a link.
- **Why:** it's the version I find easy to understand.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current. The free API.Bible plan includes it; live since 2026-12-22.

## Free, permitted sources only
- **Date:** 2026-12-22
- **Decision:** licensed services for modern versions, free versions built in, and my hard copy with page photos and takeaways for Jesus Calling. I'll also ask the publishers for permission.
- **Why:** I don't want to pay for anything. Claude won't copy full copyrighted Bibles or the Jesus Calling PDF into the app, even for private use. This also keeps sharing possible later.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current

## Original look in the mood of Scroll The Bible
- **Date:** 2026-12-22
- **Decision:** the catalog offers original designs with the qualities I like. It doesn't copy Scroll The Bible's or Bible Gateway's screens.
- **Why:** Claude can rebuild the features but can't clone their exact designs. I expect to choose something close to Scroll The Bible's feel.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current. My picks are in the next entry.

## Look and layout picks
- **Date:** 2026-12-22
- **Decision:**
  - **Look:** Clean page by default, with a Light/Dark switch that keeps the same colors in lighter or darker tones.
  - **Verses:** classic book lettering, centered. Words fade in line by line, firm snap to each verse, double-tap to like, text size slider.
  - **Home:** a verse on top, four tiles, then three boxes for what is left today. Bottom tab bar.
  - **Streak:** build both the beads on a cord and the small flame, with a setting to switch.
  - **Bible:** flowing page, "Read around this verse" on every verse, and a way to compare versions. Two stacked versions is not a reading view.
  - **Discover:** both mood buttons and shelves.
  - **Saved:** both collection covers and one list with labels. Star for Best, flame for Hits hard.
  - **Devotional:** both tonight's page and the year calendar. Favorite days come back each year. No page photos.
  - **Name:** the app says "Devotional" everywhere, not "Jesus Calling".
  - **On/off settings:** new background for each verse, background changes with the time of day, match the background to the topic, dark reader at night, mix Discover into the feed.
- **Claude's proposals, not confirmed by me:** beads are the default streak; background settings start off and use soft tints; Compare opens as a panel; covers sit above the list and filter it; the calendar opens from a button on tonight's page.
- **Not picked:** a weekly grace day, turning a verse into a picture.
- **Source:** my catalog answers, Claude Code chat, 2026-12-22.
- **Status:** Current. Replaces the page photos in "Free, permitted sources only".

## Clickable design approved, with four changes
- **Date:** 2026-12-22
- **Decision:** I approve the [Bible App design](https://claude.ai/artifact/W8uBcFggg7e3zdDn6pL5ZW) with these changes:
  - A number above the text size slider, in both places it appears.
  - A place to see which books, chapters and verses I've read.
  - The + must not cover the words "New collection".
  - Text always fits its box, by resizing or adjusting it. This is a standing rule, above all for collection names in Saved.
- **How Claude built the reading record (not confirmed by me):** it's under "What I've read" on Your reading. A verse counts after two seconds on screen in the feed.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current.

## Highlights with notes, a Journal, and a backup
- **Date:** 2026-12-22
- **Decision:** I can highlight text in the Bible and attach notes, saved in a journal. My data is backed up to the private site.
- **How Claude built it (I said both worked on my iPhone; the details weren't confirmed one by one):**
  - Four colors: yellow, rose, green and blue. In another version, the whole verse is marked.
  - The Journal is a tab in Saved, newest first, with search and filters.
  - The backup runs by itself, joins changes from two devices, and keeps the last copy of each of the last 30 days of use.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current.

## My Verses note is loaded word for word
- **Date:** 2026-12-22
- **Decision:** I approved Claude's list. My exact words replace the shortened ones, once. My own edits in the app stay on top with the note's words below, and anything I removed stays removed. December 21 is one day with both notes. Jeremiah 29:11 keeps its own save beside 29:10-14. Home gets a fourth box, Today's Psalm, because the note says one or two psalms a day.
- **Left out:** the verse text I had copied, because the app shows the verse itself.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current.

## NLT and NIV both come from API.Bible
- **Date:** 2026-12-22
- **Decision:** one free API.Bible key gives both the NLT Catholic Edition and the 2011 NIV. No YouVersion account is needed.
- **How Claude built it (not confirmed one by one):**
  - The key stays on the site's server. A chapter is fetched only when I open it, and saved copies are used for 30 days at most, which is API.Bible's rule.
  - King James stands in, and is marked, when a chapter can't be loaded or a version doesn't have it.
  - Word search looks in the World English Bible while I'm in NLT or NIV.
  - Saves from my note switched to NLT, except Proverbs 23:7 and Matthew 7:22-23, which I wrote in King James.
  - API.Bible requires a report of which chapters are viewed. The app sends it with random numbers, not my name or notes.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current. Replaces YouVersion as the plan for NIV.

## The app is named My Cross and opens with Luke 9:23
- **Date:** 2026-12-22
- **Decision:** the app is called My Cross. I wanted its verse in the app permanently, perhaps as a startup animation.
- **Why:** the name comes from Luke 9:23: "let him deny himself, and take up his cross daily, and follow me."
- **How Claude built it (not confirmed one by one):** each fresh start draws a white cross on dark red, shows the name, then brings the verse in line by line. It lasts about 4.5 seconds, and a tap skips it. The web address, folders and database keep the old name.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current. Live.

## App icon: red Bookmark on a dark background
- **Date:** 2026-12-22
- **Decision:** the icon is a ribbon in the app's crimson (`#7A1C2C`) with a white cross, always on near-black (`#171213`). I picked it (C3, Bookmark) from a [catalog of 25 icons](https://claude.ai/artifact/7MxuczkKc5WBH8H5EWc4uc).
- **Why:** I first wanted the background to follow light and dark mode. On my iPhone it didn't switch, and Claude found no way for a web app to do that: the iPhone keeps the picture it copied when the app was added. So I chose always dark.
- **Source:** my catalog answers and Claude Code chat, 2026-12-22.
- **Status:** Partly replaced on 2026-12-23: the ribbon is now Weathered stone (see the last entry). The Bookmark design and the always-dark background still stand. It replaced the white book icon, kept as `design/icon-old-book.png`.

## The passcode page stays plain, and its 400 days restart
- **Date:** 2026-12-23
- **Decision:** no new look for the passcode page. The 400 days a device is remembered start over each time I open the app online.
- **Why:** I'll hardly ever see the page. It comes back only on a new device, after website data is cleared, if the passcode changes, or after 400 days without opening the app online.
- **Source:** Claude Code chat, 2026-12-23.
- **Status:** Current. Live. Its button and message color changed to Weathered stone later that day.

## The main color is Weathered stone, not crimson
- **Date:** 2026-12-23
- **Decision:** the app's main color is Weathered stone, a warm gray-brown (`#5B4C40`; soft tan `#C1A592` in dark mode), and the icon's ribbon matches it. I picked it (E) from a [catalog of six colors](https://claude.ai/artifact/EQGDNdBc4e4NRxezSiV492). The layout stays, and so does the range of hues from deep to faint.
- **Why:** crimson felt too aggressive. I wanted a stoic, calm feel.
- **How Claude built it:** every crimson shade was worked out again from the new color, on the opening, the passcode page and the app. The gold moon, highlight colors, feed backgrounds, and the blue and gold collection covers didn't change.
- **Source:** my catalog answers and Claude Code chat, 2026-12-23.
- **Status:** Current. Live. Replaces the crimson (`#7A1C2C`) in the look picks, the opening and the icon.
