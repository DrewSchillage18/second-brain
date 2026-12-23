# Bible App - Current Brief

## Goal
One app, for only me, that lets me scroll the Bible one verse at a time like social media, read the whole Bible in the versions I use, and keep my Jesus Calling reading in the same place. I may share it later, like [[Taskflow]]. It may become a mobile app later.

**Status:** the app is named **My Cross**. It opens with Luke 9:23 and has a dark Bookmark icon. Its main color is Weathered stone (`#5B4C40`), which replaced crimson on 2026-12-23. The real app is live on its private site with NLT Catholic Edition (the default), NIV, KJV, World English Bible, my Verses note, a backup, and highlights with a Journal (see [[Bible App - Decision Log]]). I confirmed on my iPhone the first version, backup, highlights, the opening, the feed fix, the loaded note, the dark icon, and one NLT and one NIV chapter, also in Airplane Mode.

## Last reviewed
2026-12-23, 03:41

## Where things are
- Look catalog: [Bible App look and layout](https://claude.ai/artifact/7pXEQMZWkwQ1WDevnAuzSR). The page is only there; its working file was temporary.
- Clickable design of every screen: [Bible App design](https://claude.ai/artifact/W8uBcFggg7e3zdDn6pL5ZW). I approved it on 2026-12-22 with four changes, listed in the Decision Log. It uses 23 sample chapters in KJV and World English Bible only.
- Icon catalog: [My Cross icons](https://claude.ai/artifact/7MxuczkKc5WBH8H5EWc4uc), 25 options. Its file is `design/icon-catalog.html` in the code folder.
- Color catalog: [My Cross colors](https://claude.ai/artifact/EQGDNdBc4e4NRxezSiV492), 6 options. `design/color-catalog.mjs` builds it.
- The app: https://bible-app-6d41c7e2.drew-tasks-2026.workers.dev, behind a passcode only I know. Changing it (steps in `DEPLOY.md`) locks every device until the new one is entered. A device is remembered for 400 days, and the count restarts each time I open the app online.
- Code folder: `~/Documents/Claude/Bible App`, separate from Taskflow. `DEPLOY.md` there has the test and deploy steps; `design/` holds the approved design.
- Backup: the `bible-app-data` database in my Cloudflare account. It also keeps the NLT and NIV chapters I've opened.
- API.Bible key: stored in Cloudflare as the secret `API_BIBLE_KEY`, never in notes or page code.

## What I want (interview, 2026-12-22)
- **Versions:** NLT is the default. I also use NRSV Anglicised Catholic Edition (the one I own), KJV and NIV, plus a set of popular versions. I don't want versions to be just links.
- **Books:** Catholic, 73 books.
- **Opens on:** a home screen.
- **Feed order:** I can switch it (Bible order, random, topic).
- **Look:** one verse fills the screen, rich backgrounds, the lettering and layout, smooth scrolling. I want to see options, including color palettes.
- **What bothers me in Scroll The Bible:** paywall or ads, too few versions, weak saving, hard to read in context.
- **Discover:** topics and moods, my own saves coming back, people and stories, background on a verse.
- **Reading goal:** I choose between chapters, verses and minutes.
- **Jesus Calling:** at night by default, with a setting for morning or no set time.
- **Device:** iPhone, and it works offline (falls back to a built-in Bible).
- **Tracking:** I tap to mark a chapter read, with streaks.
- **First version is finished when:** my Verses note is loaded in, NLT works everywhere, and it replaces both Scroll The Bible and Bible Gateway.

## Features from my Verses note
The note itself is on my phone, called "Verses".
- Book tracker: 15 books read (1 and 2 Thessalonians, Revelation, Matthew, James, Daniel, 1 and 2 Peter, 1 and 2 John, Romans, Galatians, Ephesians, Philippians, Colossians).
- Reading queue: Hebrews, then Jude, with Proverbs (one chapter a day) and Psalms (one or two a day) beside it.
- Collections I name myself (for example "Manifest, Mentality, Success"). A verse can be in more than one.
- Save any size: a verse, a range, a chapter or a book, each with my own label and the version it came from.
- Two levels above a like: Best (⭐️) and Hits hard (!!!!).
- Jesus Calling journal: 11 favorite dates with my takeaways (Mar 27, Apr 21, Jun 18, Nov 1, 12, 19, 22, Dec 9, 16, 19, 21), links to passages (Nov 1 with Psalm 25), and favorites that come back each year.
- "Read around this verse", search that forgives misspellings, and merging of repeats (Jeremiah 29:11 and December 21 are each in the note twice).

## Where each text comes from (researched 2026-12-22)
| Text | Plan |
|---|---|
| NLT | Connected: the Catholic Edition, 73 books, through API.Bible's free Starter plan (non-commercial, up to 3 copyrighted versions, 5,000 requests a month). Tyndale's own NLT service closes January 1, 2027. |
| KJV, World English Bible | Built in, and used offline. World English Bible has a Catholic Edition. |
| NIV | Connected: the 2011 edition, 66 books, with the same API.Bible key. YouVersion isn't needed. |
| ESV | Crossway's own service, free for personal use. |
| NRSV Catholic, Anglicised | No free service found. Asked Petradi (they handle the rights for Friendship Press) on 2026-12-23. |
| Jesus Calling | No free source an app can use. Called "Devotional" in the app. My hard copy, my takeaways, linked verses, and a link to the official edition. |

## What still needs work
- [x] Me: test on my iPhone (2026-12-23): six checks passed, offline included. NLT in the Feed, Saved and Compare weren't separate checks.
- [x] Me: submit the [HarperCollins Christian permission form](https://www.harpercollinschristian.com/permissions/) for Jesus Calling (submitted 2026-12-23).
- [ ] Waiting on HarperCollins Christian about Jesus Calling. They reply four to six weeks after a complete form, and may want more pages than my sample PDF.
- [ ] Waiting on Petradi (NCCrights@petradirights.com) about the NRSV Anglicised Catholic Edition. Emailed by 2026-12-23; only the automatic reply so far. Their rules say apps need special permission and may have a fee.
- [ ] When either one replies: show Claude before I agree to or pay for anything. No reply means no permission.
- [x] The API.Bible question is answered: the free plan opens both NLT Catholic Edition and NIV, so no message is needed.
- [x] Me: create the free API.Bible account (2026-12-22). YouVersion isn't needed.
- [x] Me: the dark icon is on my iPhone (2026-12-23). That was the red ribbon.
- [ ] Me: add the app to my Home Screen again for the Weathered stone icon, and check the new color on my iPhone. First check that "Last backed up" in Settings is recent, because removing the old one can erase what's saved on the phone.
- [ ] Taskflow: set "Get in touch to get permissions" to Waiting, and "Password" and "Test everything on my iPhone" to Done. Claude offered to do it, and I haven't answered.
- [ ] Me: finish "Transfer content": the Bible & Faith windows in Safari are left. "Delete all former bible resources" and "Create a phone widget" wait on it.
- [x] Me: the passcode page keeps its look (2026-12-23), so the "Password" task in Taskflow can be marked Done.
- [x] "Build V1 of the app" and the two design tasks are Done in Taskflow, so their links no longer need changing (2026-12-22).
- [x] Me: pick an app name (My Cross, 2026-12-22).
- [x] Me: pick an app icon (dark Bookmark, 2026-12-22).
- [x] Me: paste my full Verses note (2026-12-22).
- [x] Me: mark the 12 finished Bible App tasks Done in Taskflow (2026-12-22). Seven are left open, steps 31 to 37.
- [x] Claude: make a separate code folder and put the private site online (2026-12-22).
- [x] Claude: check that World English Bible's Psalm numbers match mine (2026-12-22; the well-known psalms checked match).
- [x] Claude: load my Verses note after showing me the plan (2026-12-22).
- [x] Claude: connect NLT Catholic Edition and NIV (2026-12-22).
- [x] Claude: let the feed scroll back past where I left off (2026-12-22; up to 2,000 verses each time the app opens).

## Next milestone
Check the first version against its finish line above. What's left to judge is whether it replaces Scroll The Bible and Bible Gateway for me.

## Known limits
- A Claude artifact can't load Bible text from outside services, so the real app has to be its own private site.
- Licensed text can't be permanently downloaded, so NLT and NIV need internet the first time I open a chapter. Opened chapters work offline for up to 30 days; King James stands in for the rest.
- NIV doesn't have the seven extra Catholic books or Daniel 13 and 14. King James shows there.
- Esther and Daniel 3 are numbered differently across versions, so Compare doesn't line up there.
- Douay-Rheims numbers most Psalms differently from my note, so it isn't the fallback.
- World English Bible leaves out a few verses KJV has (such as Acts 8:37), and KJV's Esther has 16 chapters instead of 10.
- The app icon can't follow light and dark mode, because the iPhone keeps the picture it copied when the app was added.
- The catalog was checked at desktop and phone sizes in a browser, not on my iPhone.
