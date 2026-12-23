# Bible App - Current Brief

## Goal
One app, for only me, that lets me scroll the Bible one verse at a time like social media, read the whole Bible in the versions I use, and keep my Jesus Calling reading in the same place. I may share it later, like [[Taskflow]]. It may become a mobile app later.

**Status:** the real app is live on its private site with NLT Catholic Edition (the default), NIV, KJV, World English Bible, my Verses note, a backup, and highlights with a Journal (see [[Bible App - Decision Log]]). I confirmed the first version, backup and highlights on my iPhone. NLT, NIV, the loaded note and the feed fix aren't checked there yet.

## Last reviewed
2026-12-22, 21:53

## Where things are
- Look catalog: [Bible App look and layout](https://claude.ai/artifact/7pXEQMZWkwQ1WDevnAuzSR). The page is only there; its working file was temporary.
- Clickable design of every screen: [Bible App design](https://claude.ai/artifact/W8uBcFggg7e3zdDn6pL5ZW). I approved it on 2026-12-22 with four changes, listed in the Decision Log. It uses 23 sample chapters in KJV and World English Bible only.
- The app: https://bible-app-6d41c7e2.drew-tasks-2026.workers.dev, behind a passcode only I know. Changing it (steps in `DEPLOY.md`) locks every device until the new one is entered.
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
| NRSV Catholic, Anglicised | No free service found. Ask Friendship Press. |
| Jesus Calling | No free source an app can use. Called "Devotional" in the app. My hard copy, my takeaways, linked verses, and a link to the official edition. |

## What still needs work
- [ ] Me: test on my iPhone: NLT and NIV in the Feed, Bible, Saved and Compare, my loaded note, scrolling back in the feed, then a chapter I've already opened in Airplane Mode.
- [ ] Me: send the permission messages (drafts are in the chat from 2026-12-22): Friendship Press (NRSV Catholic), then HarperCollins Christian Publishing (Jesus Calling). None sent yet. The API.Bible question is answered: the free plan opens both NLT Catholic Edition and NIV.
- [x] Me: create the free API.Bible account (2026-12-22). YouVersion isn't needed.
- [ ] Me: in Taskflow (the 14 build tasks arrived on 2026-12-22), set "Build V1 of the app" to wait on "Test everything on my iPhone, including offline", remove its link to "Find PDFs on my own", and mark the two design tasks done.
- [ ] Me: pick an app name.
- [x] Me: paste my full Verses note (2026-12-22).
- [ ] Claude: with my approval, update the finished Bible App tasks in Taskflow.
- [x] Claude: make a separate code folder and put the private site online (2026-12-22).
- [x] Claude: check that World English Bible's Psalm numbers match mine (2026-12-22; the well-known psalms checked match).
- [x] Claude: load my Verses note after showing me the plan (2026-12-22).
- [x] Claude: connect NLT Catholic Edition and NIV (2026-12-22).
- [x] Claude: let the feed scroll back past where I left off (2026-12-22; up to 2,000 verses each time the app opens).

## Next milestone
Pass the full iPhone test, offline included, and pick an app name. Then check the first version against its finish line above.

## Known limits
- A Claude artifact can't load Bible text from outside services, so the real app has to be its own private site.
- Licensed text can't be permanently downloaded, so NLT and NIV need internet the first time I open a chapter. Opened chapters work offline for up to 30 days; King James stands in for the rest.
- NIV doesn't have the seven extra Catholic books or Daniel 13 and 14. King James shows there.
- Esther and Daniel 3 are numbered differently across versions, so Compare doesn't line up there.
- Douay-Rheims numbers most Psalms differently from my note, so it isn't the fallback.
- World English Bible leaves out a few verses KJV has (such as Acts 8:37), and KJV's Esther has 16 chapters instead of 10.
- The catalog was checked at desktop and phone sizes in a browser, not on my iPhone.
