# Morningside Thai website: context and pipeline

First pass built 2026-12-31 by Lonestar Web Studios as a design preview for the owner, following the pipeline in the Hu's Cooking demo.

## The business

| Fact | Value | Source |
|---|---|---|
| Name | Morningside Thai Restaurant | morningsidethai.com |
| Address | 2473 South Braeswood Blvd., Suite A, Houston, TX 77030 | morningsidethai.com, Google |
| Phone | (713) 661-4400 | morningsidethai.com, Google |
| Email | Morningsidethai.tx@gmail.com | morningsidethai.com contact block |
| Hours | Mon-Fri 11am-9pm, Sat-Sun noon-9pm | morningsidethai.com; matches Google |
| Lunch special | Mon-Fri 11am-2:30pm, Sat 11:30am-2:30pm, from $10.95 | Menu page; Toast prices match |
| Story | Family owned since 1985, 3-4 generations; "between Houston Medical Center and NRG Stadium"; caters for medical staff | About text on morningsidethai.com |
| Google rating | 4.4 from 1,308 reviews (2026-12-31) | Google Maps listing |
| Ordering | https://order.toasttab.com/online/morningside-thai-restaurant | Current site |
| Party trays | 23 trays with prices | Toast online ordering, Party Trays |
| Social | Instagram @morningsidethai_htx, Facebook page 234687846398435, Yelp morningside-thai-houston-3 | Current site |
| Current site | SpotHopper template (site, social and email marketing) | Site footer |

## Current website (morningsidethai.com, SpotHopper)

What the new design changes:

- The home page opens behind a stack of pop-ups (order, reservations, catering, events) and then a slideshow; there are no prices or dishes on it, only a wall of about 70 photos.
- Catering is an external form with no prices, although the Toast page already lists 23 party trays. The new page puts the trays and prices on the page with a builder that writes the order email.
- The lunch special, the best reason for Medical Center staff to come, is buried at the bottom of the menu page. The new page puts it second, with a live clock.

## To confirm with the owner before launch

1. Protein prices. The menu page prints "$14.95/+" and then "Chicken or Pork +$13.95, Beef or Shrimp +$15.95, Crispy Pork +$16.95, Duck or Combo +$18.95". Those read like full prices, and chicken is lower than the $14.95 base. Toast shows a single $14.95. The preview shows $14.95 and says some proteins cost more.
2. Saturday lunch starts at 11:30am on the menu, but the restaurant opens at noon on Saturdays.
3. The About text says "open for more than 20 years, since 1985". The preview says "since 1985".
4. How many people each party tray serves, any catering minimum, delivery fee and lead time. The "Suggest trays" rule (one main tray per 8 people, a 12-piece roll tray per 12, a rice tray per 16, a half gallon of Thai tea per 10) is a placeholder.
5. Which address catering emails should go to (the preview uses the contact email above).
6. Permission to use the photos and Yelp quotes, and a logo file. The preview uses a text mark because no logo file was found.
7. Photo captions come from the photo descriptions on the current site and were not all checked by eye (the catering photo especially).
8. Whether to keep SpotHopper for reservations, gift cards, events and jobs, or replace those forms.

## Design

- Subject: a family Thai restaurant a few minutes from the Texas Medical Center, popular for lunch and catering.
- Colour: taken from the blue-and-white bowls in their photos and the red dining room wall. Porcelain blue `#1d3f91`, navy `#14295e`, curry `#e39a2d`, chili red `#c8322b`, rice white `#fbf7ef`, teak `#2e2119`.
- Type: Young Serif (headings), Figtree (text), from Google Fonts. Self-host before launch.
- Signature elements: a lunch clock ("Lunch special is on now, 1 hr 12 min left") and a bowl-rim pattern drawn after their serving bowls. Dish photos are round, like plates.
- Page order: opening photo, lunch special, six dishes, menu, catering builder, reviews, visit.
- Catering builder: headcount to suggested trays, +/- on every tray, running total and price per person, then "Email this order" or "Copy". Nothing is stored or sent by the site.
- Menu: section list beside the dishes on desktop, sticky section bar on phones, search, "Next" button, and photos on some dishes.

## Files

| Path | What it is |
|---|---|
| `data/menu.py` | Dishes, prices, lunch, party trays and photo choices. Edit this for menu changes. |
| `template.html` | Page layout and fixed copy |
| `build.py` | Writes `index.html` from the two files above |
| `styles.css`, `script.js` | Look and behaviour (open now, lunch clock, menu, tray builder) |

Hours are written in three places: the `template.html` table, the hero line, and `OPEN` and `LUNCH` at the top of `script.js`.

Photos are linked from static.spotapps.co (the current site's image host) because the build machine could not download them. Download them into `assets/img/` and point `IMG` in `data/menu.py` and the two photos in `template.html` at the local copies before launch.

## Not yet checked

The page was built and checked for errors (ids, tags, script syntax) but not viewed in a browser, because no browser was available on the build machine. Open it at desktop and phone widths, test each control and read the console before sending.

## Next steps

Pipeline step 6 and 7 from the Hu's Cooking CONTEXT: push to lonestarwebstudios/MorningsideThai with GitHub Pages (https://lonestarwebstudios.github.io/MorningsideThai/) (keep the preview banner and `noindex`), then email the owner the link and the items above.
