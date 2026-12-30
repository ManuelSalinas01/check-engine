# How to research a car

## Rules for the whole job

- **True before complete.** Never invent a figure, part number, code, price, bulletin, VIN or source. A smaller honest result beats a padded one. If the car is rare, very new or very old and sources are thin, build less and say so.
- **Warn at once.** As soon as a recall, or what the person describes, suggests that their car may not be safe to drive, tell them, without waiting for the end: what it is, how to check it by VIN, that the recall repair is free, and whether to leave the car standing until then.
- **Respect blocks.** If a site refuses automated reading (Reddit did, for the original), use other sources and tell the person at the end. Never look for a way around it.
- **Keep the owner private.** Nothing about them goes into searches, addresses or the finished files. If they gave their VIN, leave off its last six characters on outside sites.
- **Ask before** installing anything, downloading a program, spending money, or making anything visible to other people. The normal route needs none of that. Saving the public documents and data this job names is fine.
- **Use helpers.** Run each research thread below as its own agent, up to six at a time. Without agents, do the threads one after another. Give every helper the full path of the project folder, the rule sheet to read, its brief from this prompt fitted to this car, the language to write in, and the one file it writes. Ask for a short reply: what is solid, what is missing, which sites refused, and what it found wrong in `notes/car.md` or an earlier file. Correct those files at once, and tell the helpers that come later which sites refused. Do not read all their notes yourself; the files are for the next helper.
- **Save as you go.** Note every finished step and helper in `notes/progress.md`. A helper's file counts as finished only once that helper has replied. After an interruption, keep what is finished and have half-written files completed by the same helper or a new one. If web searches stop working because of a limit, finish what you can, ask the person to type "continue", and then redo the threads that came up short.
- **Talk plainly** to the person, in their language: what is done and what comes next, without file names or research jargon.

## Step 2. Pin down the car

Do this yourself, with a few searches. Write two files.

**`notes/car.md`**, two to three pages, which every helper reads first:
- The exact car: year, make, model, generation or chassis code and the years it covers, any facelift, and anything that changed during the model year, with the build month (recalls and bulletins often give it). If it was not sold in that year or the name fits several cars, take the closest match, write down what you assumed, and go on.
- Every version sold that year: bodies, engines and transmissions (with their codes if a good source gives them), drivetrains, trims. The guides cover all of them; the galaxy covers the person's engine, in every body and with every transmission. If they do not know which of several quite different engines or transmissions is theirs, cover the most common ones, write down that you assumed it, and start the name of every entry that fits only one of them with it: "2.7 oil pan leak", "CVT belt slip".
- What the person says about the car: faults, mileage, changes made to it, missing papers. The threads look into that first, but they write for every owner of this version and never mention this one car, neither in a search nor in the files they write.
- The country: theirs if they gave it, otherwise the one that their language, spelling or this computer's region setting points to, otherwise the United States if the car was sold there, otherwise its main market. Use that country's units, currency and official databases for recalls, complaints and crash tests.
- The language of everything the person will read: the one they write in, with the words owners there use (American: transmission, trunk, hood; British: gearbox, boot, bonnet).
- Which neighboring years and sister models share its engine, transmission or platform, so their sources count too.
- Where its owners talk: the main forums and clubs, which of them refuse automated reading, and the names and codes owners use.
- What it is known for: 20 to 30 likely weak points, with bulletin or campaign numbers if you know them, sorted by the four threads of step 5. These are leads to check, not facts.
- Shared ids: 30 to 35 entries that several threads will link to, mostly big symptoms, each with its type and the one thread that writes it. Start from this list, drop what the car cannot have and add what it needs: *engine* check-engine-light, rough-idle, misfire, loss-of-power, stalling, poor-fuel-economy, oil-leak, coolant-leak, overheating, noise-cold-start, burning-smell; *chassis* vibration, shudder, noise-clunk, noise-whine, abs-traction-lights, pulling-to-one-side, uneven-tire-wear, harsh-shifting; *cabin* no-start, weak-battery, battery-replacement, software-update, warning-lights-random, water-leak, noise-rattle; *owner* scan-tool, recall-check, oil-change, coolant-change, transmission-fluid-change. For an electric car the engine thread has range-loss, reduced-power, will-not-charge, slow-charging, drain-while-parked and coolant-leak instead, and weak-battery and battery-replacement become weak-12v-battery and 12v-battery-replacement. The replacement, the update, the recall check and the fluid changes have the type `fix`; written as a topic they could not fix anything.

**For a car sold in the US**, also save what the road safety agency NHTSA holds on that year: every owner complaint, recall, investigation and service bulletin. One car can be filed under several names, and none of them has everything: the 2018 F-150 has 133 complaints and the newest recalls as `F-150`, and 1,834 complaints and nearly all bulletins as `F-150 SUPER CREW`. So let the script list the names first, then save all that are this car, in one call and with a time limit of 10 minutes, because big sellers take a few:

```
python kit/nhtsa.py 2018 ford
python kit/nhtsa.py 2018 ford "F-150" "F-150 SUPER CREW" "F-150 SUPERCAB" "F-150 REGULAR CAB"
```

That makes four tables in `notes/`, one record per line, which the helpers can search without using up web searches. Every call replaces them, so never run it for another year or model. Read through the recalls yourself now, for the rule on warnings. Copy the addresses of the names with new complaints into `notes/car.md`: whoever counts complaints links all of them. NHTSA sorts by model, not by engine, so a bulletin in the list may be for another engine. If the script cannot get through, fetch the addresses in it with another tool.

**`car.json`**, which names the galaxy and its star clusters:

```json
{
  "name": "2014 Subaru Outback",
  "short": "Outback",
  "make": "Subaru",
  "systems": {
    "engine": "Engine", "drivetrain": "Drivetrain", "suspension": "Steering and suspension", "brakes": "Brakes",
    "wheels": "Wheels and tires", "electrical": "Electrical", "interior": "Interior", "infotainment": "Screen and audio",
    "hvac": "Heating and A/C", "lighting": "Lighting", "body": "Body", "maintenance": "Maintenance",
    "buying": "Buying and owning", "modding": "Mods and upgrades", "hidden-features": "Hidden features"
  }
}
```

`name` is year, make and model only: the search ignores every word in it, so a trim like "Long Range" would stop people from searching for range. `short` is what owners call the car, at most about 16 characters; it becomes the title and the app's name. The keys of `systems` are lower-case English words with dashes; the names beside them are what the person sees.

Fit the systems to the car, 12 to 18 of them, each with at least 4 entries. Add what it has: convertible roof, hybrid system, battery and charging, motors, turbo and intake, diesel emissions, four-wheel drive, bed and towing, air suspension, sliding doors, driver assistance. Drop what it does not have; an electric car has no engine cluster.

## Step 3. The complete guide

Six threads. Each helper reads `notes/car.md` and `kit/rules-research.md`.

1. **`notes/guide/versions.md`**: every version sold that year with list price and delivery charge; contents and price of every package and single option; what the sport, luxury or off-road trim really changes; paint colors with codes, interior colors and materials, and which versions they were limited to; how other countries differed and which generation the year belongs to there; how the versions show in the VIN.
2. **`notes/guide/powertrain.md`**: for every engine its code, layout, size, bore and stroke, compression, injection, power and torque with rpm, and fuel grade; transmissions with codes and ratios, final drive, all-wheel drive; tested performance, official economy or range, tank or battery size; fluids with grade and capacity; spark plugs, filters and other service part numbers; official service intervals; known weak points with their bulletins; every recall for this year with its number; extended warranties and lawsuits. For an electric car: battery type and usable size, charging speeds and plug, motors, cooling.
3. **`notes/guide/chassis.md`**: sizes inside and out, weight by version, cargo space, turning circle, towing; suspension design and how it differs by version; alignment figures; brake sizes by version; steering; factory wheel sizes and offsets, bolt pattern, hub bore, lug thread and torque, tire sizes and pressures, spare; what fits from sister models; airbags and crash ratings; special mechanisms such as a folding roof, sliding doors or a bed.
4. **`notes/guide/interior.md`**: standard and optional equipment by version; seats, wheel, dials and trim; audio systems, screens, phone, cameras and driver assistance, with their limits; everything inside that can be changed or retrofitted, such as CarPlay and Android Auto, screens, steering wheels, seats, lighting and speakers, with rough price and difficulty; interior bulb sizes; known interior failures.
5. **`notes/guide/exterior.md`**: every cosmetic item that can be changed, from factory and aftermarket, with brand, rough price, fit and difficulty: grille, bumpers, lips, fog lights, headlights, tail lights and bulb types, skirts, spoilers, diffusers, mirrors, badges, exhaust tips, wheels and offsets that sit flush, paint, wrap, tint rules, trim deletes; what changed in looks between the years of this generation and which parts swap across them.
6. **`notes/guide/ownership.md`**: every realistic power path with brand, price and measured gain (intake, exhaust, tune, forced induction, engine or transmission swaps); springs, coilovers, bars, differentials and brakes; changes that cause trouble; then usual yearly repair cost, common failures by mileage, reliability ratings, insurance, yearly tax, inspection and emission-zone rules in its country, current used prices by version, what to check before buying, and how it compares with its obvious alternative.

When the notes are in, one more helper reads them all plus `kit/rules-report.md` and writes **`reports/<car> complete guide.md`**. It has tables for at least versions, engines (size, bore and stroke, compression, power, tested times), gear ratios, sizes and weights, colors, fluids and service parts, suspension, wheels and brakes, things to change (maker, price, gain) and recalls, and a short section on other countries. Faults and recalls get at most a fifth of its length, because the galaxy explains them; looks, options, upgrades and running costs get the room.

## Step 4. The VIN guide

Four threads, same rules; each also reads `notes/guide/versions.md`. They can run beside the writer of step 3.

1. **`notes/vin/structure.md`**: what each character means for this car, checked against real VINs in the official decoder (in the US, NHTSA's vPIC at `vpic.nhtsa.dot.gov/api`, which also takes partial VINs) and the maker's own VIN filing; plants; serial ranges and build dates (recall documents, also from other countries, often list both); whether trim or packages show in the VIN at all; how VINs or frame numbers differ in other markets.
2. **`notes/vin/codes-labels.md`**: the maker's own codes beyond the VIN: model or type code, option codes; what every field on the door-jamb and other labels means.
3. **`notes/vin/stickers-options.md`**: the options and prices in `versions.md` checked against real window stickers, with their codes and whatever is missing there; how to get a car's original sticker, build sheet or parts-catalog entry from its VIN, and which of those services really have the data rather than a guess rebuilt from public specs.
4. **`notes/vin/real-cars.md`**: 25 or more real VINs of cars sold in this country, from public listings (where listings hide them, a few from forums and auctions will do), with trim, colors, options and source (no names or plates); patterns in them; how to confirm each option by looking at the car.

Where makers tend to record options, as leads to check: GM on an RPO code label, on newer cars a QR code; BMW, Mercedes-Benz and Porsche in option codes that belong to the VIN; Volkswagen group on a sticker with PR codes in the trunk and service book; Ford and Stellantis in window stickers and build sheets by VIN; Honda, Tesla and others partly in the VIN itself; Toyota and Lexus in the dealer's records by VIN, because their door label gives body, transmission, market and colors but no packages; Subaru in a model and option code on the body label. European VINs carry less than American ones, and Japanese-market cars have a frame number instead. A car from before 1981 has a short VIN: what counts is the maker's data plate, the code and part VIN stamped on the engine, and the original papers. A casting number only shows that a part could be right.

One more helper then writes **`reports/<car> VIN guide.md`** from these notes, `notes/guide/versions.md`, `kit/rules-report.md` and the first guide. It opens with what the VIN can and cannot tell. Its core is lookup tables: the position-by-position decode; VIN prefix to version; serial ranges and build dates; model codes; label fields; which options each VIN type could or could not have, with prices; colors by version; real example VINs, their last six characters written as xxxxxx; ways to get a car's original options, best to worst; how to confirm each option on the car. If the VIN says little, build the guide on the plates, stickers, stamped numbers and papers instead, and leave out tables that would be empty. For a classic that is often faked, open with how to tell a real one.

Real cars and stickers often prove the first guide wrong on a price or a rule. Correct it wherever they did. Neither guide mentions mistakes of the other.

## Step 5. The problems

Four threads. Each helper reads `notes/car.md`, `car.json`, `kit/rules-research.md` and `kit/rules-entries.md`, plus the guide notes for its area and, for recalls, bulletins and warranties, `notes/guide/powertrain.md`, and writes one file of entries. The original's four files had 74, 61, 86 and 49 entries; aim for about the same, ordinary wear included, and fewer if this car has fewer real issues. Start from the weak points in `notes/car.md`, then go through the list below.

1. **`entries/engine.json`**: deposits, misfires, rough idle, hesitation, cold-start noise, timing chain or belt, variable valve timing, oil use and leaks, water pump, coolant loss, thermostat, overheating, coils and plugs, crankcase breather, injectors and fuel pumps, fuel vapor system, oxygen sensors, catalyst, air sensors, throttle, mounts, economy, smells and smoke, the usual fault codes with one entry per family (P0300-P0308, P0171/P0174, P0420/P0430, P0442-P0456, P0128). Also the cleaning debates owners have, and at what mileage each problem shows up. With a turbo: boost leaks, wastegate, intercooler. For a diesel: EGR, particulate filter, AdBlue, glow plugs. For a hybrid: battery pack, its cooling, inverter. For an electric car instead: battery pack, range loss, charging and charge port, motors, inverter, cooling loop, reduced power. For a car without engine electronics, instead of sensors and codes: carburetor and choke, points and timing, vapor lock, valve clearance.
2. **`entries/chassis.json`**: harsh, late or slipping shifts, shudder, resets, limp mode, clutch and shifter; differentials, transfer case, axles, driveshaft; clunks, ball joints, arms, bushings, links, struts, air suspension; shimmy, tire wear, alignment, lowering and lifting; steering faults; stability and ABS lights; squeal, pulsation, seized calipers, parking brake; tire pressure warnings, wheel bearings, tire limits; towing.
3. **`entries/cabin.json`**: battery drain, alternator, starter, keys, phone key and start button, windows, locks, trunk, sunroof and water leaks; screen, audio, Bluetooth, cameras, driver assistance; air conditioning and heating, with the heat pump of an electric car; headlights, bulbs, condensation; sticky, cracked or worn trim and seats; airbag light; paint, rust, rattles, wind noise; folding roof, sliding doors or bed.
4. **`entries/owner.json`**: hidden features and service menus with exact button sequences, resets, key-fob tricks; the maintenance intervals, fluids and tools owners really use, with the debates about them, the scan tool for this make, which jobs are easy, dealer against independent prices; one entry that explains what the maker's bulletins, dealer messages, warranty programs and recalls are, and which of them are free; buying checks, high-mileage reports, good and bad years, this engine against the others; popular first changes, sister-model parts that fit, changes that cause trouble; what it is like to live with: winter, tall drivers, fuel grade. For an electric car also home charging, battery health and warranty. For a classic also fuel and oil for old engines, new parts that fit badly, signs of a fake.

## Step 6. Proofread, then check the facts

Run `python kit/build.py` once. It writes `review.txt` (every entry with its write-up, and every link as a sentence) and lists what breaks the rules. If links name a shared id that nobody wrote, have that entry written now, or drop the id. If two files use the same id, merge the two yourself now, because a proofreader edits only its own file.

**First, four fresh helpers proofread**, one per entries file. Each reads `kit/rules-entries.md`, `review.txt` and its own file, edits only that file, and does no research:
- It rewrites whatever a non-mechanic would stumble over: main point first, plain words, every condition, warning and useful figure kept.
- It reads each link of its file as a sentence, removes the wrong ones, and adds the missing ones on its own entries, also to ids in other files.
- It makes sure that no step is dangerous and no safety warning is missing.
- It checks its file with `python kit/build.py engine.json` (its own name) until nothing is left to fix; bulletins it lists are for the fact check. That also writes its links as sentences into `review-engine.txt`.
- It replies with what looks wrong, contradictory or doubled in the other files.

Settle what they reported. Merge duplicates with `same_as` (the original had 14), after moving what only the duplicate says into the entry that stays.

**Then six fresh helpers check facts and do nothing else**, one per entries file and one per guide. Do not skip this: in the test run nine of ten claims were fully right in the entries that went through it, and fewer than eight of ten in the others. The figures nearly always were; what gets lost when a source is shortened is a condition, a cause or the end of a story. Each reads `kit/rules-research.md`, `kit/rules-entries.md` and its file; for a guide, instead of the entry rules, `kit/rules-report.md` (its "no new research" is meant for the writer) and the notes behind the guide, which hold the VINs and addresses that it leaves out. It goes through all of its file, beginning where a mistake would cost an owner most: safety first, then what a recall, bulletin or warranty covers, orders and pays for, then big repairs and advice to buy or replace a part. For each entry, and in a guide for each figure, it
- opens the listed pages, for a recall or bulletin the newest document itself, and compares every figure, date, condition and cause, and the end of every story. A page reader only sums a page up, so it asks for the exact words: which vehicles, on what condition, who pays;
- searches once more, also in NHTSA's tables, for whatever the text says does not exist or is not known, and opens the bulletins that `python kit/build.py engine.json` (its own name) says its entries overlook;
- reads the repair steps for the worst case the entry describes, such as a brake pedal that sinks to the floor or an oil light on the highway: is each step still safe, and does it say whether the car may be driven?
- corrects its file, and puts a lost condition or warning back even where that makes an entry longer than usual, up to 130 words; a second example goes first;
- writes each correction into `notes/facts-engine.md` (its own name): what the text said and what the page really says. Before it ends, it reads what the others noted there and corrects the same facts in its own file;
- replies with its corrections, the places in other files that repeat them, and the entries it did not get to.

Then finish it yourself. Carry the corrections into every place that still repeats the old fact, both guides included. Add a list `"common"` to `car.json` with the ids of the ten symptoms that owners of this car report most; the opening panel shows them in that order. Then run `python kit/build.py` again.

## Step 7. Build and test

If the person does not write English, first translate the fixed texts in `kit/page.html`, its `lang` and its list of filler words. Otherwise the page is finished work: change it only to fix a fault or if the person asks.

`python kit/build.py` must end with "Built … Check Engine.html". Open that file in a browser you can control (serve the folder locally if it cannot open files) and check, fixing what fails:
- The whole galaxy, one system, and one symptom with many causes, at about 1920×1030, 1280×740, 1080×1870 (upright) and 390×844 (phone). Nothing cut off (on the phone long names beside a star may end in "…"), no names on top of each other.
- With a graphics card: moving gas behind the stars, and a chosen star that is a large lit ball with a surface. A test browser without one shows flat glowing dots on a painted spiral instead; that is the built-in fallback, not a fault.
- Clicking a star, a system name, a cause in the panel, Back, Escape, "Whole galaxy", zoom, drag, "Hide systems".
- Search with ten things an owner would type: whole sentences ("my car shakes when I stop"), a fault code inside a range, a part, slang.
- No errors in the browser console, and every entry opens with its own title. Do that check in batches of 150 with half a minute between them; browsers block faster address changes.
