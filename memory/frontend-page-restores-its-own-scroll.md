---
name: frontend-page-restores-its-own-scroll
description: After going back, a frontend page must restore its own scroll position; the router does not reset it.
scope: [frontend]
area: [src/views]
strength: note
source: learned
citation: https://github.com/music-assistant/frontend/pull/3894
added: 2027-01-01
---
Most views share one scroll container, and the router leaves it alone when the user goes back. A page with its own content around its lists calls `useHistoryScrollRestore` and gives every `ItemsListing` on it `restore-state="back"`, so that only the page scrolls. A page that is one list (the library lists, a playlist, a podcast) uses `:restore-state="true"` and the list scrolls itself.

**How it shows up:** a page without this can open at the scroll offset of the page the user came from. The unit tests can't see it, because happy-dom has no layout. Check in a real browser, with the page left scrolled down and with it left at the top.
