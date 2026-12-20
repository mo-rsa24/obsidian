---
aliases: [cookie, session cookie, HttpOnly, Set-Cookie, SameSite, HTTP cookie]
link-skip: [cookies and cream, cookies & cream, chocolate chip cookies, Biscuits]
standard: vault-note v2
---

# HTTP Cookie

Up: [[Networking]]

Information Technology, Networking. A cookie travels in [[HTTP]] headers, is kept from script and from other sites by its HttpOnly, Secure and SameSite attributes, and is what lets a [[CORS]] request carry a login.

**A cookie is a small named value a server sets with a `Set-Cookie` header; the browser stores it and sends it back on every later request to that site, which is how a site remembers a session.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches cookies writes the rest around it.

## Where to learn this

**HTTP cookie**, a value the server sets and the browser sends back. Also: cookie, session cookie, HttpOnly, SameSite.

**Textbooks**

- Computer networking: a top-down approach, section 2.2.4, User-server interaction: cookies: [pages 138 to 140](http://127.0.0.1:8765/system-design/computer-networking-a-top-down-approach.pdf#page=138). The four parts of cookie technology, then Susan's visits to Amazon worked through: the server creates ID 1678 and sends `Set-cookie: 1678`, the browser files it beside eBay's 8734, and every later request carries `Cookie: 1678` so the site's database can recognise her, a week later included.
- System design big archive, Cookies vs Sessions: [pages 322 to 323](../../Mathematics/references/textbooks/system-design/system-design-big-archive.pdf#page=322). Data kept in the cookie itself and sent on every request, against a session where the cookie holds only a session ID that the server looks up in its store.
- System design big archive, Session, Cookie, JWT, Token, SSO, and OAuth 2.0 Explained in One Diagram: [pages 36 to 37](../../Mathematics/references/textbooks/system-design/system-design-big-archive.pdf#page=36). The session ID cookie beside the other ways a site keeps a login: tokens, JWTs, single sign-on, OAuth 2.0 and QR code login.
- System design big archive, Cookies Vs Sessions Vs JWT Vs PASETO: [pages 26 to 27](../../Mathematics/references/textbooks/system-design/system-design-big-archive.pdf#page=26). Cookies and sessions as one authentication mechanism, with session data on the server referenced by a client-side cookie, and the scaling cost that pushes some systems to JWTs.

**Videos**

- Hussein Nasser, HTTP Cookies Crash Course, Section 1: Creating Cookies, 4:15 to 14:38: [watch](https://www.youtube.com/watch?v=sovAIX4doOE&t=255s). Creating cookies, the first section of a course that goes on to their properties, types and security. Chapter-timed.
- Hussein Nasser, SameSite Cookie Attribute Explained by Example (Strict, Lax, None & No SameSite), SameSite=Strict, 1:10 to 6:00: [watch](https://www.youtube.com/watch?v=aUF2QCEudPo&t=70s). The strictest SameSite value shown by example, before the Lax, None and missing-attribute chapters. Chapter-timed.
- Hussein Nasser, HTTP Cookies Crash Course, Section 2: Cookie Properties, 14:38 to 44:00: [watch](https://www.youtube.com/watch?v=sovAIX4doOE&t=878s). The attributes a cookie can carry. Chapter-timed.
- ByteByteGo, Session Vs JWT: The Differences You May Not Know!, Session authentication, 0:18 to 1:23: [watch](https://www.youtube.com/watch?v=fyTxwIa-1U0&t=18s). Session authentication, before the chapters on the JWT flow. Chapter-timed.
- Codist, 100+ System Design Concepts For Beginners - Part 02, Sessions, Cookies & JWTs, 12:07 to 12:55: [watch](https://www.youtube.com/watch?v=FD8eLBOBOvw&t=727s). Sessions, cookies and JWTs in one minute. Chapter-timed.

**Our plans and chapters**

- [Django, refreshed](/home/molef/goal-setting/learning/system-design/foundations/textbook/06-django-refresher.md), system-design/foundations, chapter 06, section 6.2. Follows the admin login with `curl -c` and `-b` and a cookie jar file, where the POST needs the `csrftoken` cookie sent back as a form field or Django answers 403.
- [System Design: Security and Auth](/home/molef/goal-setting/learning/system-design/security-and-auth/MASTER_PLAN.md), system-design/security-and-auth. Session auth beside JWT auth for one login, and a source that recommends an HttpOnly cookie while the next reads the token in JavaScript; it holds goals and no plans yet.

**Figures**

- <a href="/home/molef/goal-setting/learning/system-design/security-and-auth/artifacts/figures/jwt/how-jwt-works.jpg"><img src="/home/molef/goal-setting/learning/system-design/security-and-auth/artifacts/figures/jwt/how-jwt-works.jpg" width="200" alt="Seven numbered cards of a JWT login flow, the three-part token structure, a Node.js sign and verify example, and lists of advantages and use cases"></a> PyCode on X, "How JWT Works": [the post](https://x.com/pyzcode/status/2097698541355561367), [what it shows](/home/molef/goal-setting/learning/system-design/security-and-auth/artifacts/figures/jwt/README.md#how-jwt-worksjpg). Card 5 lists an HttpOnly cookie as the most secure place to keep the token, and the best-practice panel repeats it. The next card sends the token in a `Bearer` header, which code cannot copy out of an HttpOnly cookie; the cookie design has the server set it and the browser send it on every request, which reopens CSRF unless `SameSite` or a CSRF token blocks it ([the reading](/home/molef/goal-setting/learning/system-design/security-and-auth/sources/jwt/SOURCES.md#where-the-picture-contradicts-itself)).

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook page range was read with pdftotext after the chapter tables in `Textbooks.md` and a page-text search for "cookie" across the four system design books; System design interview mentions cookies once, as a CDN cache key. Each video's chapter list was read with `cache-video-chapters.py`, and each line is described from its chapter title and the video title only. Each chapter and plan was read at its title and the section named. Left out: the big archive's 5 REST API Authentication Methods (page 403), one line on session authentication issuing a cookie. The bare word "cookie" is used 46 times on 35 lines of the learning tree. 29 lines mean the HTTP cookie (HttpOnly, `Set-Cookie`, SameSite, a cookie jar for `curl`, CSRF); the other 6 are the food in product-data-validation's test products ("cookies and cream", "Chocolate Chip Cookies", a pack reading "Cookies" against a title reading "Biscuits"), and the `link-skip` phrases catch all 6. The Computer networking: a top-down approach lines were read with pdftotext on 2026-10-24, found through the book's back-of-book index and its outline in `Textbooks.md`.
