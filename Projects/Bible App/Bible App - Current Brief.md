# Bible App - Current Brief

## Goal
One app, for only me, that lets me scroll the Bible one verse at a time like social media, read the whole Bible in the versions I use, and keep my Jesus Calling reading in the same place. I may share it later, like [[Taskflow]]. It may become a mobile app later.

**Status:** the interview, the look picks and the clickable design are done and approved (see [[Bible App - Decision Log]]). The real app isn't started.

## Last reviewed
2026-12-22, 17:49

## Where things are
- Look catalog: [Bible App look and layout](https://claude.ai/artifact/7pXEQMZWkwQ1WDevnAuzSR). The page is only there; its working file was temporary.
- Clickable design of every screen: [Bible App design](https://claude.ai/artifact/W8uBcFggg7e3zdDn6pL5ZW). I approved it on 2026-12-22 with four changes, listed in the Decision Log. It uses 23 sample chapters in KJV and World English Bible only.
- Code folder: not made yet. It will be separate from Taskflow.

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
| NLT | API.Bible, free Starter plan (non-commercial; reported 3 copyrighted versions and 5,000 requests a month). It lists an NLT Catholic Edition. Tyndale's own NLT service closes January 1, 2027. |
| KJV, World English Bible | Built in, and used offline. World English Bible has a Catholic Edition. |
| NIV | YouVersion's developer platform (calls its tools free and names NIV; full terms not read). |
| ESV | Crossway's own service, free for personal use. |
| NRSV Catholic, Anglicised | No free service found. Ask Friendship Press. |
| Jesus Calling | No free source an app can use. Called "Devotional" in the app. My hard copy, my takeaways, linked verses, and a link to the official edition. |

## What still needs work
- [ ] Me: send the three permission messages (drafts are in the chat from 2026-12-22): API.Bible first (does the free plan include NLT Catholic Edition and NIV?), then Friendship Press (NRSV Catholic), then HarperCollins Christian Publishing (Jesus Calling). None sent yet.
- [ ] Me: create the free API.Bible and YouVersion developer accounts.
- [ ] Me: in Taskflow (the 14 build tasks arrived on 2026-12-22), set "Build V1 of the app" to wait on "Test everything on my iPhone, including offline", remove its link to "Find PDFs on my own", and mark the two design tasks done.
- [ ] Me: pick an app name.
- [ ] Me: paste my full Verses note again before Claude loads it, so my exact wording is kept.
- [ ] Claude: make a separate code folder, then build.
- [ ] Check before building: that the free API.Bible plan really includes NLT Catholic Edition (its pages are unclear), and that World English Bible's Psalm numbers match mine.

## Next milestone
The design is approved. Next: the separate code folder, the Psalm number check and the private site with the built-in Bibles.

## Known limits
- A Claude artifact can't load Bible text from outside services, so the real app has to be its own private site.
- Licensed text can't be permanently downloaded, so NLT and NIV need internet.
- Douay-Rheims numbers most Psalms differently from my note, so it isn't the fallback.
- The catalog was checked at desktop and phone sizes in a browser, not on my iPhone.
