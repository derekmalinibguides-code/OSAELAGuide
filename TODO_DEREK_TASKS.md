# Manual Action Items for Derek (Non-Automated / Personal Tasks)

This document tracks curriculum decisions, real-world media assets, and institutional details that require Derek's direct input rather than AI generation.

---

## 0. Restore classroom videos (blocked Netlify / Git LFS) — HIGH PRIORITY
Git LFS pointers for the videos below were pushed to GitHub, but the actual binary objects are **missing on the LFS server (404)**. That breaks Netlify clone/checkout. Pages now show **Coming soon** placeholders; the `.mp4` files were removed from the repo so deploy can proceed.

**When you have the original files again:**
1. Compress each video (target roughly under 50–80 MB, or under 100 MB if avoiding LFS).
2. Prefer hosting on YouTube/Vimeo/Cloudflare Stream and embedding, **or** re-add compressed files under the paths below and push with a working LFS upload (`git lfs push --all`).
3. Restore embeds in:
   - `part-v-diploma/04-exemplar-index.html` (three PRTT walkthroughs)
   - `index.html` hero (`assets/osaflybysmall.mp4` + existing `assets/osaflyby_poster.jpg`)
   - Matching strings in `scripts/guide_content_part2.py` if you regenerate pages
4. Set Netlify env `GIT_LFS_ENABLED=true` only if videos are back in-repo via LFS.

| Asset | Intended path | Approx. original size |
|-------|-----------------|------------------------|
| PRTT Format walkthrough | `Guides/Alberta Diploma/Personal Response Writing/PRTT Format - All Levels.mp4` | ~190 MB |
| PRTT Exemplar walkthrough | `Guides/Alberta Diploma/Personal Response Writing/PRTT Exemplar - All Levels.mp4` | ~174 MB |
| PRTT Rubric walkthrough | `Guides/Alberta Diploma/Personal Response Writing/PRTT Rubric Walkthrough - All Levels.mp4` | ~77 MB |
| Homepage hero flyby | `assets/osaflybysmall.mp4` | ~7.6 MB |

- [ ] Locate original MP4s (not LFS pointer stubs)
- [ ] Compress / re-host
- [ ] Re-embed on the pages above and remove “Coming soon” placeholders
- [ ] Confirm Netlify deploy still succeeds

---

## 1. Physical Media & Photo Assets
- [ ] **Annotated Book Spread Photo (`part-iii-method/02-annotation.html`):**
  - Take a clean, high-resolution photo or scan of a real student or teacher book spread showing level 3 margin annotations (T·M·E micro-claims written in pen/pencil).
  - Save the image to `assets/images/annotated-spread-model.jpg` (or `.png`).
- [ ] **Shakespeare Film Festival Archive Photos (`part-vii-signature/`):**
  - Select 3–5 production stills, behind-the-scenes student photos, or festival screening photos from past years (e.g. from `In action/` or school archives).
  - Save to `assets/images/film-festival/` for inclusion in the showcase gallery.

---

## 2. Institutional Details & Teacher Roster
- [ ] **Teacher Contact Directory (`index.html` & `part-i-program/02`):**
  - Confirm room numbers and grade assignments (emails confirmed):
    - Derek Malin (`derek.malin@epsb.ca`)
    - Kim Moan (`kimberley.moan@epsb.ca`)
    - Sam Chau (`sam.chau@epsb.ca`)
    - Heather Taschuk (`heather.taschuk@epsb.ca`)
- [ ] **Makeup Exam Logistics (`part-i-program/05`):**
  - Confirm the official room number and proctoring schedule for Tuesday/Friday after-school exam sittings.
- [ ] **Classroom Extension Library Access (`part-iv-texts/01`):**
  - Confirm open hours / sign-out procedures for the extension libraries in Room 209 and 212.

---

## 3. Curriculum & Calendar Calibrations
- [ ] **Annual Term Milestones (`part-ii-pathways/05`):**
  - Review the generated 10-month Assessment Calendar to verify that OSA-specific mock exam windows, IB Oral recording dates, and semester transitions align with the school district's operating calendar.
- [ ] **Late Work Policy Specifics (`part-i-program/05`):**
  - Confirm departmental consensus on late penalties for major essays (e.g., standard EPSB guidelines, deduction caps, or cutoff windows).
- [ ] **Part VII Architectural Decision (`part-vii-signature/`):**
  - Confirm preference: Keep Part VII as a unified single-page guide (`index.html`) featuring both the assignment brief and the classroom photo gallery, or formally re-split into `index.html`, `01-shakespeare-film-festival.html`, and `02-in-action.html`.

---

## 4. External Study Subscriptions & Licenses (`part-viii-resources/01`)
- [ ] **School-Paid vs. Family-Purchased Tools:**
  - Confirm which digital resources are provided free via school license (e.g., ThinkIB) vs. free public library cards (Edmonton Public Library digital access for Solaro) vs. optional parent purchases.
