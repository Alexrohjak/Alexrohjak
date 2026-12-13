<div align="center">

<img src="banner.svg" alt="Alexander Rohde Jakobsen. IT student in Bergen, graduating June 2027. I build things for the web and the cloud, and coach climbing." width="100%" />

</div>

<p align="center">
Third-year IT student at HVL in Bergen. This page is about <b>how I build</b>.<br>
For who I am, the story is on my website (coming soon) and on <a href="https://www.linkedin.com/in/alexander-rohde-jakobsen-b0bb76291/"><b>LinkedIn</b></a>.
</p>

<div align="center">

<img src="route.svg" alt="The route so far: grew up in Kuala Lumpur, A Levels 2023. HVL in Bergen, BSc Information Technology from 2024. Climbing coach at Bergen Klatreklubb since 2024. Developer intern at Nettnaut Frontiers since June 2026. Externship at Avo Consulting, November 2026. Graduating June 2027, next hold: a first job in tech." width="100%" />

</div>

<h3 align="center">Tech I work with</h3>

<div align="center">

**Languages**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=ts%2Cpy%2Chaskell&theme=light" />
  <img src="https://skillicons.dev/icons?i=ts,py,haskell&theme=dark" alt="TypeScript, Python, Haskell" height="44" />
</picture>

<br>

**Web**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=react%2Cnextjs%2Castro%2Cvite&theme=light" />
  <img src="https://skillicons.dev/icons?i=react,nextjs,astro,vite&theme=dark" alt="React, Next.js, Astro, Vite" height="44" />
</picture>

<br>

**Cloud and tools**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=firebase%2Ccloudflare%2Caws%2Cgit&theme=light" />
  <img src="https://skillicons.dev/icons?i=firebase,cloudflare,aws,git&theme=dark" alt="Firebase, Cloudflare, AWS, Git" height="44" />
</picture>

</div>

---

<h3 align="center">What I've built, and what it's made of</h3>

**[Toparchy](https://toparchy.io)** · in development · [about the build](https://github.com/Alexrohjak/toparchy)

A strategy game played on a real world map, with themed collections and sealed-bid auctions.

- **Made of:** Next.js 15 and React 19 on the front, Firestore and Cloud Functions behind it, Mapbox for the map, Tailwind for styling.
- **Kept honest by:** more than 2,200 automated tests in Vitest, run in CI with GitHub Actions, and Firestore security rules that decide what each player may read and write.
- **My part:** built during my internship at Nettnaut Frontiers, where I have written most of the code.

**[Forge](https://forge.alexander-rohde-jakobsen.workers.dev)** · [code](https://github.com/Alexrohjak/riftbound-deck-forge)

A deckbuilder for the Riftbound card game that starts from the cards you actually own.

- **Made of:** one rules engine in pure TypeScript with no input or output of its own, used by both a React web app and a command-line tool. The API is a single Cloudflare Worker on a D1 database.
- **Kept honest by:** 567 tests, and 33 legality checks that a deck must pass before it can be saved.
- **The hard part:** the rules. I read both official rulebooks cover to cover, because community guides miss rules that change which decks are legal.

**[Premier League predictor](https://beste-dat158-prosjekt.streamlit.app/)** · [code](https://github.com/HVL186474/premier-league-predictor)

Pick a home team and an away team and get the chance of a home win, a draw or an away win.

- **Made of:** Python and scikit-learn, with a Streamlit app on top. The model is a logistic regression on the difference in Elo rating between the two teams.
- **Kept honest by:** comparing models on one season and reporting final numbers on a later season the model had never seen, plus pytest for the code.
- **My part:** a group project with a classmate in the machine learning course at HVL.

---

<h3 align="center">How I work</h3>

I write down what I'm building before I build it. Each of the projects above started
from a written plan, and each has tests that run before changes go out.

That habit comes from **Nettnaut Frontiers**, where I've been a developer intern since
June 2026. I helped a senior mentor develop a set of rules for building software with
AI coding agents in a structured and secure way, and I was its first test user.
I'm also AWS certified.

---

<h3 align="center">Currently</h3>

- Building my personal website with Astro, in the same colours as this page
- Working on Toparchy
- Looking for a first job in tech from summer 2027: internships, summer jobs and graduate positions
