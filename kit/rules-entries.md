# Entry rules

The galaxy is a map of entries. Each entry is one star: a symptom, a cause, a fault code, a fix, a part, or a piece of owner know-how. The reader owns the car and is not a mechanic.

**Which entries.** Leave out what this car does not have, and faults that nobody reports on it. The exception is ordinary wear that reaches every car (mounts, bushings, wheel speed and oxygen sensors, window motors, blower fan, speakers, cloudy headlights, worn seats and steering wheel) and the everyday fault codes: they get an entry anyway, with the words "ordinary wear, not a known fault of this car", and no sources if you found none. A worn part and its replacement are one entry, unless the fix serves several causes. Every fault behind a recall, service bulletin or warranty extension gets an entry in the file whose parts it concerns, or a line in the entry for the same symptom if it is small or concerns rare equipment; no entry is just a list of bulletins. Fluids and service intervals belong in the owner file; the others link to them.

Write one JSON file (UTF-8), an object with one item per entry:

```json
{
  "rough-idle": {
    "label": "Rough idle",
    "type": "symptom",
    "system": "engine",
    "also": "shaky idle, shakes at stop lights, shudders when stopped",
    "summary": "Shaking at a stop once the engine is warm, sometimes with revs that rise and fall.\n- Most common: carbon on the intake valves, then oil in the spark plug wells.\n- Less common: a vacuum leak or a dirty throttle body.\nOwners report it from about 60,000 miles.",
    "how": ["Read the fault codes, even if no light is on.", "Look for oil or water in the spark plug wells.", "Swap the coil and plug to another cylinder and see if the misfire follows.", "Clean the throttle body and check the intake hoses for leaks.", "If it stays rough, have a shop look at the intake valves with a camera."],
    "caused_by": ["intake-valve-carbon", "misfire", "vacuum-leak"],
    "leads_to": ["stalling"],
    "fixed_by": ["walnut-blasting"],
    "related": ["vibration"],
    "sources": ["https://..."]
  }
}
```

| Field | Rule |
|---|---|
| id (the key) | Lower-case words with dashes. Use the shared ids in `notes/car.md` exactly. |
| `label` | The name beside the star. At most 26 characters (13 Chinese, Japanese or Korean signs), sentence case, unique, no brackets, understood at a glance: "Clunk over bumps", "P0420 catalyst code". |
| `type` | `symptom`: what the owner notices. `cause`: what is wrong. `code`: a fault code or family ("P0300-P0306 misfire"). `fix`: something you do. `part`: something you buy. `topic`: good to know. |
| `system` | One key from `car.json`: where an owner would look for it. |
| `also` | Other words, codes and numbers people may search for. Verbs in the form they type them: "died on the highway", "slams into gear". |
| `summary` | As short as the matter allows: 30 to 60 words for a part, a fix, a code or a small fault; up to 90 for a symptom, a topic, or a costly or dangerous fault; up to 130 for an exact sequence of steps, a merged entry, or limits that would otherwise be lost. To shorten, drop history and second examples first, never a condition or a warning. Main point first, in short paragraphs or "- " lines separated by `\n`. If it only affects some versions (engine, transmission, body, years, build date), say so in the first sentence. Keep every figure that helps: mileage, cost, part number, year limit. Recall and program numbers stay, because the owner needs them at the dealer. Name a bulletin only if it gets the owner a repair, only the newest for each version, and say what it is: "show the dealer Ford's repair bulletin 22-2104"; older numbers go into `also`, spelled as in `notes/nhtsa-bulletins.tsv` if there is one. Keep real doubt, in words: "owners disagree", "not confirmed on this year". No web addresses, no markdown, no talk about the research, no "one thread says, another says". |
| `how` | Needed for symptoms, causes and codes, left out for the others: 3 to 6 short steps, usually 4 or 5. Cheap and likely checks first, then the repair, then when to go to a shop or stop driving. If versions need different steps, say which are for which. The page shows these as general repair advice, so keep prices, part numbers, torque figures and "this model is known for" out of them. |
| `sources` | Addresses of pages that state it, best the ones you opened; for a bulletin or recall the document itself, not a page that lists it. For a page inside a long document add it: `....pdf#page=294`. If all you saw was a search result, say in the write-up that it is not confirmed. If you found nothing, leave the list empty and write a few plain sentences without figures; the page then says that there is no source. |

**Facts.** When your file is done, hold every sentence against the pages you list for it. If none states it, add one that does, or begin it with "As a rule of thumb" and leave figures out. From memory you may only add general safety advice and plain descriptions of ordinary wear, both without figures. Tell an owner's story to its end: what else was changed, and what finally cured it. A middle value or range of your own needs the words "own count". For a time limit give the rule ("8 years from the first sale"), not only what it means today. Before you write "not a known fault", search the bulletins and complaints for the part, the symptom and every code, for all engines. For a test say what a good part does, what else gives the same result, and what has to be unplugged first. With a price say what it includes, and first whether a recall or free program covers the job. If a source reports a danger, say so in plain words and say what the driver should do. For every modification say what it switches off or makes worse.

**Safety.** Give the real warning wherever it applies: airbags and seat wiring, high-voltage hybrid and electric parts (orange cables are for a trained shop), xenon headlights (high voltage on any car), fuel under pressure, hot coolant, brakes, working under a lifted car, compressed springs, A/C refrigerant, powered roofs and doors. A step about brakes, steering, tires, fuel or fire ends with whether the car may still be driven, for the worst case the entry describes; "engine off" comes after "stop where it is safe". For an open recall the fix is the maker's free remedy; say whether that is a shop visit or a software update. Removing or fooling emission, airbag, immobilizer or odometer parts is never a fix: if owners do it, say that it is illegal or dangerous and give the real repair.

**Links** are what make the map useful.
- `caused_by`, `leads_to`, `fixed_by`, `fixes`, `parts` and `related` hold lists of entry ids. Write a link on one of the two entries, always one in your own file.
- Each link must read as a true sentence: "Worn engine mounts cause vibration", "Walnut blasting fixes intake valve carbon".
- Give every symptom its real causes, usually about three, every cause what it leads to and what fixes it, every fix what it fixes. Most entries end up with 4 or 5 links, big symptoms with more; a single one is rare. A bad part that produces a symptom is a cause of it. A code has causes and fixes like a symptom; an engine code leads to check-engine-light. Topics only take `related`; use that only where a reader of the one would want to open the other next.
- While writing, link only to ids in your own file or among the shared ids. When proofreading, any id in `review.txt` will do.
- An entry that turns out to be the same as another one gets `"same_as": "the-id-that-stays"`. Its name, sources and links are then merged into that one, but its write-up and steps are dropped, so first move every fact and step that only it has.

**Check your file** with `python kit/build.py engine.json` (its own name instead of engine). It changes nothing, and writes all links of that file as sentences into `review-engine.txt`. It also names links to shared ids that another helper has not written yet; those are fine. For a US car it lists NHTSA's bulletins that name a fault code of an entry but are not mentioned in it: open the newest for each engine, put what helps the owner into the entry, and leave out what concerns another car.
