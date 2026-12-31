# 2000 Mazda Miata: what the VIN tells you, and what only the car can

The VIN of a US 2000 Mazda MX-5 Miata tells you five things: Mazda built it in Hiroshima, it is a second-generation two-door convertible, it has the 1.8 liter engine, it left the factory with two front airbags, and it is a 2000 model. It also carries a check digit that exposes copying errors, and a serial number. It **cannot** tell you the version, the transmission, the packages, the color or the build month. Base, LS and Special Edition, manual and automatic, all start **JM1NB353**, and no public list of Special Edition serials was found. Those answers are on the car: the paint code and build month on the driver's door label, a "Hard-S" sticker for the Suspension Package on the passenger side, the trim, and the gears themselves. A real Special Edition shows paint code **23E**, parchment trim, a 6-speed and a 3.9 rear axle together. A 6-speed without 23E is most likely a swap. No service was confirmed to deliver an original window sticker for a 2000 Miata from its VIN, so the car's own papers are worth more than any paid report.

## Ten of the first eleven characters never change; the ninth is the check digit

VINs in this guide end in xxxxxx in place of the serial number.

| Position | On this car | Meaning | How sure |
|---|---|---|---|
| 1-3 | JM1 | passenger car made by Mazda, Japan | firm: Mazda's filings for 1998 and 2001 |
| 4-5 | NB | MX-5, second generation | firm: Mazda's filings for 1998 and 2001, NHTSA's decoder for 2000 |
| 6 | 3 | "Coupe" series, two-door convertible | meaning firm; the exact position is our reading of decoder tests |
| 7 | 5 | driver and passenger front airbags | same |
| 8 | 3 | 1.8 liter engine, "BPD" | same |
| 9 | 0-9 or X | check digit | firm: federal rule |
| 10 | Y | model year 2000 (X is 1999, 1 is 2001) | firm |
| 11 | 0 | Hiroshima | firm: Mazda's filings for 1998 and 2001; the decoder agrees for 2000 |
| 12-17 | xxxxxx | serial number | firm; it carries no published meaning |

Sources: Mazda's filings of [April 1997](https://vpic.nhtsa.dot.gov/mid/home/displayfile/7f653c7d-f783-4256-bb35-bc385b02671e) and [May 2000](https://vpic.nhtsa.dot.gov/mid/home/displayfile/686f1ff9-aaa3-4515-9219-3cb0ec037709), and [NHTSA's decoder](https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvalues/JM1NB353*Y0?format=json&modelyear=2000). Mazda's own filing for 2000 was not found. Mazda explains NB353 only as one block, so we split positions 6 to 8 by changing one character at a time and seeing which answer disappeared: the [body](https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvalues/JM1NB253*Y0?format=json&modelyear=2000), the [airbags](https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvalues/JM1NB363*Y0?format=json&modelyear=2000) or the [engine](https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvalues/JM1NB351*Y0?format=json&modelyear=2000).

Two words in decoder reports worry owners for no reason. "Coupe" is Mazda's series name, printed beside "2-door convertible" for every Miata in the [2001 filing](https://vpic.nhtsa.dot.gov/mid/home/displayfile/686f1ff9-aaa3-4515-9219-3cb0ec037709). "BPD" is Mazda's filing name for the 1.8 family; the same three letters cover a 122 hp Protege in the [1998 filing](https://vpic.nhtsa.dot.gov/mid/home/displayfile/7f653c7d-f783-4256-bb35-bc385b02671e). Neither says anything about your version. The decoder also gives a range of [126 to 154 hp](https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvalues/JM1NB353*Y0?format=json&modelyear=2000), which is a filing tolerance and not a measurement.

## One VIN start covers all three versions

| Version | Transmission | First eight characters | Cars seen |
|---|---|---|---|
| Base | 5-speed manual or 4-speed automatic | JM1NB353 | 5 |
| LS | 5-speed manual or 4-speed automatic | JM1NB353 | 8 |
| Special Edition | 6-speed manual | JM1NB353 | 16 |
| Version unclear | various | JM1NB353 | 6 |

This is our count of 35 cars offered or sold online; 23 were read on pages that opened, 12 only in search results. The version is the seller's word. In NHTSA's complaint file for the 2000 car, 21 of 29 rows carry a usable VIN start, and all 21 read JM1NB353, then the check digit, then Y0 ([NHTSA](https://api.nhtsa.gov/complaints/complaintsByVehicle?make=mazda&model=MX-5%20MIATA&modelYear=2000)). We found no US 2000 car with another start, which does not prove that none exists.

Mazda's filings have a single line for the MX-5, without version, transmission or package ([1998](https://vpic.nhtsa.dot.gov/mid/home/displayfile/7f653c7d-f783-4256-bb35-bc385b02671e), [2001](https://vpic.nhtsa.dot.gov/mid/home/displayfile/686f1ff9-aaa3-4515-9219-3cb0ec037709)). So ignore any website that reads a version out of this VIN. One of them calls cars with a 4 in ninth place "LS, manual" ([TrueVIN](https://truevin.com/vin/mazda/mx-5/2000/JM1NB3534Y0)) and cars with a 5 "Base, automatic" ([TrueVIN](https://truevin.com/vin/mazda/mx-5/2000/JM1NB3535Y0)). The Special Editions we saw include both. The ninth character is arithmetic.

## The check digit catches a typing error, not a dressed-up car

Each letter becomes a number, each position is multiplied by its weight, and the sum is divided by 11. The remainder is the ninth character; a remainder of 10 is written X ([49 CFR 565.15](https://www.law.cornell.edu/cfr/text/49/565.15)). On this car the other ten of the first eleven characters never change, so most of the work is already done:

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Character | J | M | 1 | N | B | 3 | 5 | 3 | check | Y | 0 |
| Value | 1 | 4 | 1 | 5 | 2 | 3 | 5 | 3 | - | 8 | 0 |
| Weight | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 10 | - | 9 | 8 |
| Product | 8 | 28 | 6 | 25 | 8 | 9 | 10 | 30 | - | 72 | 0 |

The products add up to **196**. The six serial digits have the weights 7, 6, 5, 4, 3 and 2, which gives a shortcut:

**196 + 7a + 6b + 5c + 4d + 3e + 2f, divided by 11. The remainder is the check digit.**

Letters a to f are the serial digits from left to right. Take the invented serial digits 1, 0, 0, 0, 0, 1: 196 + 7 + 2 = 205. Eleven goes into 205 eighteen times (198) and leaves 7, so the ninth character would be 7. We tried the shortcut on four published 2000 VINs, and it was right every time. For a 1999 Miata replace 196 with 187, for a 2001 with 133 (our arithmetic, each tried on one VIN).

A wrong result means that someone misread a character, or worse; go back to the plate. A right result only shows that the number was copied cleanly. It says nothing about what the car is.

## Serials for 2000 run from about 139,000 to 156,500

These are observations, not Mazda's limits. No official first or last number was found.

| Model year | Serials seen, rounded | VINs looked at, about | Source |
|---|---|---|---|
| 1999 | 100,000 to 138,700 | 715 | [AutoDetective](https://www.autodetective.com/directory/1999/mazda/mx-5-miata/) |
| **2000** | **138,900 to 156,500** | 463 | [AutoDetective](https://www.autodetective.com/directory/2000/mazda/mx-5-miata/) |
| 2001 | 200,100 to 219,500 | 550 | [AutoDetective](https://www.autodetective.com/directory/2001/mazda/mx-5-miata/) |

The 2000 numbers carry on from 1999, and 2001 begins a new block. Another list shows a 2000 car just under 138,800, seen only in a search result ([ClearVin](https://www.clearvin.com/en/vin-explorer/mazda/mx-5-miata/2000/)), so the change of year falls near 138,700. The span of about 17,700 numbers is not a production figure: nobody has shown that every number was used, or which markets share the count.

### Special Editions cluster, but other versions sit among them

| Serial, thousands | Special Edition | LS | Base | Version not given |
|---|---|---|---|---|
| 139-143 | 0 | 4 | 1 | 3 |
| 144 | 3 | 0 | 1 | 1 |
| 145 | 2 | 1 | 0 | 0 |
| 146 | 2 | 0 | 0 | 0 |
| 147 | 3 | 0 | 0 | 2 |
| 148 | 1 | 1 | 0 | 0 |
| 149 | 1 | 1 | 0 | 0 |
| 150 | 3 | 0 | 0 | 0 |
| 151 | 1 | 0 | 1 | 0 |
| 153-155 | 0 | 2 | 2 | 0 |

This is our count of the 35 cars above plus one more [LS at Hypercars](https://hypercars.io/listing/102781). The first row includes a 6-speed car that one site calls a Special Edition and another an LS. All 16 Special Editions lie between about **144,600 and just over 151,000**, but 8 of the 24 cars in the 144 to 151 rows are something else. In two places a Special Edition and another version are fewer than a dozen numbers apart. So a serial inside the band proves nothing. One far outside it is a reason to look harder, no more, because 16 cars are a small sample of 3,000.

### Claims such as "#1367 of 3000" have no visible proof

| Claimed number | Serial, about | Where it was claimed |
|---|---|---|
| 157 | not known | reader's comment at [Hypercars](https://hypercars.io/listing/101191) |
| 1367 | 147,000 | [ClassicCars.com](https://classiccars.com/listings/view/1507925/2000-mazda-miata-for-sale-in-manheim-pennsylvania-17545) |
| 1576 | not known | Autotrader Classics, seen only in a search result |
| 2482 | 150,000 | [CarsForSale](https://www.carsforsale.com/vehicle/details/117323330) |

None of these sellers says where the number is printed. Mazda's brochure names no plaque, number or certificate for the 2000 car ([Mazda brochure](https://www.auto-brochures.com/makes/Mazda/MX-5/Mazda_US%20MX-5_2000.pdf)). The higher claim does belong to the higher serial, so there may be something behind them, but two cars cannot show it. Ask for a photo of the number and pay nothing extra without one.

## The build month is on the door label, and it was probably before August 2000

| Date | What it tells | Source |
|---|---|---|
| November 5, 1998 | last build date in a recall of **1999** cars; 1999 production went on to an unknown date | [NHTSA 00V032000](https://api.nhtsa.gov/safetyIssues/byNhtsaId?nhtsaId=00V032000&filter=recalls) |
| not found | first month of 2000 production | - |
| March 3, 2000 | new prices and equipment, by the day a car was shipped to its dealer, not built | [Mazda release](https://www.theautochannel.com/news/press/date/20000306/press009555.html) |
| July 10, 2000 | first build date in a recall of **2001-2003** cars | [NHTSA 03V206000](https://api.nhtsa.gov/safetyIssues/byNhtsaId?nhtsaId=03V206000&filter=recalls) |
| July 2000 / August 2000 | end of the first version and start of the facelift, European cars | [I.L. Motorsport](https://www.ilmotorsport.de/shop/documents/7384_6178054723892.pdf) |

A 2000 car was therefore most likely built no later than July 2000; that is our conclusion. No US 2000 serial was found together with its build date. If your door label shows a month, you know more than any published source.

## Mazda's codes sit on labels and castings, not in the VIN

| Code | Meaning | Where to look | How sure |
|---|---|---|---|
| NB | second-generation MX-5 | inside the VIN | firm |
| BP plus a serial number | 1.8 engine family; owners call this version BP-4W | small machined pad, left (exhaust) side, back edge of the block | firm for "BP"; the full stamp on a 2000 was not seen |
| M15M-D / Y16M-D | 5-speed / 6-speed | Mazda's papers; place on the case not found | from the **2005** manuals |
| 23E, SU, PT and others | paint | white label, driver's door jamb | firm |
| "Hard-S" | Suspension Package | information sticker, passenger door jamb | one source |
| YTKX and more characters | emission family of a 2000 Mazda | label under the hood | pattern inferred from neighboring papers |

Sources: [engine manual](https://mellens.net/mazda/mazda_miata_extra_manual/1999_2000_engine.pdf) and [MX-5 Owners Club](https://forum.mx5oc.co.uk/t/so-where-exactly-is-the-engine-number/33534) for the engine pad, 2005 manuals for the [5-speed](https://mellens.net/mazda/Mazda-Miata-2005/manual_transmission_5spd.pdf) and [6-speed](https://mellens.net/mazda/Mazda-Miata-2005/manual_transmission_6spd.pdf), [PaintScratch](https://www.paintscratch.com/colors/mazda/mahoghany-metallic-23e) for the paint label, [Redline](https://www.redlineautoparts.com/blog/miata-torsen-buyers-guide) for "Hard-S", and California's certification papers for the [2000 Protege](https://ww2.arb.ca.gov/sites/default/files/classic/msprog/onroad/cert/pcldtmdv/2000/mazda_pc_a0160242_1d8_l1.pdf) and [2001 Miata](https://ww2.arb.ca.gov/sites/default/files/classic/msprog/onroad/cert/pcldtmdv/2001/mazda_pc_a0160247_1d8_l1.pdf).

The engine number does not match the VIN, and owners know of no public list that links the two. You cannot read a date from it yourself; in 2011 a British owner wrote that a contact at Mazda UK would date an engine by its number for a fee ([MX-5 Owners Club](https://forum.mx5oc.co.uk/t/engine-date/49208), about a mid-1990s engine). "BP" alone does not prove an original engine, because other Miata 1.8s are BP too. A better sign is the cam sensor: it is at the front on 1999-2000 engines, while the 2001 engine that replaced them has variable timing on the intake cam ([Wikipedia](https://en.wikipedia.org/wiki/Mazda_B_engine)).

Codes for Mazda's options, packages and interior trim were not found. If a seller quotes one, ask where it is printed.

## The driver's door label is the most useful one on the car

| Label | Where | What to read |
|---|---|---|
| VIN plate | left end of the dash, through the windshield ([Moss](https://mossmiata.com/miata-2000)) | the number everything else must match |
| Certification label, white | driver's door opening ([1999 rule](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec567-4.pdf)) | VIN, build month, weights, paint code |
| Information sticker | passenger door jamb ([Redline](https://www.redlineautoparts.com/blog/miata-torsen-buyers-guide)) | "Hard-S" on Suspension Package cars; its other fields are not explained anywhere we could read |
| Tire label | glove box door or another accessible place ([1999 rule](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec571-110.pdf)) | tire size, cold pressure, load, seats |
| Emission label | engine bay, in plain view ([federal rule](https://www.law.cornell.edu/cfr/text/40/86.1807-01), text for 2001 on) | engine size, emission family, California or federal |
| Anti-theft labels, or the number stamped in | major body panels, engine, transmission ([1999 rule](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec541-5.pdf)) | the VIN of the car that the part came from |
| VIN on the firewall | center, in the engine bay | two VIN-check sites say so for this generation, not Mazda: [Automoli](https://www.automoli.com/en/page/vin-number-identification-plate-location/mazda/mx-5/year/2000/699f5c36-b584-11e2-9734-8c89a515ffe2), [Autobaza](https://www.autobaza.pl/miejsce-nr-vin/mazda/mx-5/mx-5-ii-nb-2372) |

No photo or drawing of a 2000 Miata label could be opened. The table shows what the rules of the time required and where owners and sellers find things.

### Field by field on the certification label

| Field | Meaning |
|---|---|
| MFD BY or MANUFACTURED BY | the company that built the car |
| Month and year | when assembly was finished, **not** the model year |
| GVWR | the most the loaded car may weigh, in pounds |
| GAWR, front and rear | the most each axle may carry, in pounds |
| "Conforms to all applicable federal..." | the maker's certification for that build date |
| VIN | must equal the dash plate |
| Type | vehicle class, here passenger car |
| Paint code | added by Mazda, not required by law |

Source: [49 CFR 567.4, 1999](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec567-4.pdf). By that rule the label, unless riveted, must not come off without being destroyed or defaced. One that is loose, creased or cleanly missing deserves a question. The Miata's own weight ratings were not found.

The tire label gives a hint about the version: it should show 185/60R14 on a Base with standard wheels and 195/50R15 on an LS or Special Edition. That is inferred from the [factory tires](https://consumerguide.com/used/1999-05-mazda-miata/), not seen on a label.

### The compliance sentence tells California from federal

| Wording on the label under the hood | What the car is |
|---|---|
| conforms to California regulations, with a class such as TLEV or LEV | California car, even if federal rules are named too |
| conforms to US EPA regulations and is certified for sale in California | federal certification, allowed in California |
| names only US EPA regulations | federal car |

Source: [California's label rules for 1978-2003 models](https://ww2.arb.ca.gov/sites/default/files/2020-05/ADA__California%20Motor%20Vehicle%20Emission%20Control%20and%20Smog%20Index%20Label%20Specifications.pdf). Order catalysts and engine computers by this label, not by the state where the car lives. The 2000 Miata's own emission family was not found. Beware of YTKXV01.8VFM in lists of 2000 Mazdas with a 1.8: it belongs to the front-wheel-drive [Protege](https://ww2.arb.ca.gov/sites/default/files/classic/msprog/onroad/cert/pcldtmdv/2000/mazda_pc_a0160242_1d8_l1.pdf).

### Panel labels show which parts are original

The Miata was on the federal list of cars whose major parts had to be marked for 2000 ([Federal Register](https://www.govinfo.gov/content/pkg/FR-1999-05-25/html/99-13159.htm)). On a convertible that means engine, transmission, hood, front fenders, doors, bumpers, rear quarter panels and trunk lid ([49 CFR 541.5, 1999](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec541-5.pdf)).

| What you find | What it means |
|---|---|
| label with this car's VIN | the part it was built with |
| label with another VIN | used part from another car; check that number too |
| maker's trademark, "R" and "DOT" | new replacement part ([49 CFR 541.6](https://www.law.cornell.edu/cfr/text/49/541.6)) |
| torn label or glue marks | someone removed it |
| nothing | repainted, or label lost; ask why |

Look at the rear edge of the front fender with the door open, near the door latch, inside the hood and in the trunk; those places come from a checklist seen only in a search result ([miata.net](https://www.miata.net/garage/Used%20Miata%20Inspection%20List%20-%20Update%202018.pdf)). A replaced panel is evidence of a repair, not of theft. If the dash, door label and title disagree, stop and ask the police or the DMV before money changes hands.

## March 3, 2000 divides Base and LS cars into two price lists

| Version | List price, shipped before March 3 | List price, shipped from March 3 | With $450 delivery, before / from |
|---|---|---|---|
| Base | $21,245 | **$20,545** | $21,695 / $20,995 |
| LS | $23,995 | **$23,545** | $24,445 / $23,995 |
| Special Edition | not on sale yet | **$25,055** | - / $25,505 |

New prices and the cuts of $700 and $450 are from the [Mazda release](https://www.theautochannel.com/news/press/date/20000306/press009555.html), delivery is from [Consumer Guide](https://consumerguide.com/used/1999-05-mazda-miata/); the earlier prices and the totals are our sums. [iSeeCars](https://www.iseecars.com/car/2000-mazda-mx__5_miata-price) prints $21,695, $24,445 and $25,505 as original prices, which matches the old lists plus delivery. Watch $23,995 on an LS: it is the old price without delivery and the new price with it.

### What each version could have

"Std" is standard, "opt" is optional. Where a cell has two entries, the first is for cars shipped before March 3, 2000 and the second from that date.

| Item | Base | LS | Special Edition | List price |
|---|---|---|---|---|
| Air conditioning | opt / std | opt / std | std | earlier price not found |
| Fog lights | opt / std | opt / std | disputed, probably std | not found |
| Windblocker | opt / std | std | as LS (inferred) | not found |
| Floor mats | opt / std | std | std, its own design | not found |
| Appearance Package: air dam, side sills, mud guards | opt | opt / std | disputed, probably std | $595 on the Base |
| Convenience Package: cruise, power locks, tweeters, windblocker | opt | cruise and locks std | cruise and locks std | $695 |
| Suspension Package | opt, manual | opt, manual | no | $995 Base, $495 LS |
| Limited-slip differential | opt, manual | std with manual | std (Torsen) | $395 |
| Antilock brakes | disputed, not in the price table | opt | opt | $550 |
| 4-speed automatic | opt | opt | no | $900 |
| 6-speed manual | no | no | std | - |
| Bose radio with cassette and CD | no; plain cassette and CD radio opt | std | std | $250 for the plain one |
| Removable hardtop | opt | opt | opt, body color | $1,500 |
| Rear mud guards alone | opt | opt | not listed | $125 on the Base |
| Rear spoiler | not stated | opt | not stated | $295 |

Prices are from [Consumer Guide](https://consumerguide.com/used/1999-05-mazda-miata/), dated March 24, 2000; whether options cost the same earlier is not known. The dates come from the [Mazda release](https://www.theautochannel.com/news/press/date/20000306/press009555.html), the equipment also from [Moss](https://mossmiata.com/miata-2000) and [Redline](https://redlineautoparts.com/blog/nb-miata-buyers-guide-1999to2005) (for the hardtop, early air conditioning, and LS mud guards and spoiler), and the Special Edition's options from [Mazda's brochure](https://www.auto-brochures.com/makes/Mazda/MX-5/Mazda_US%20MX-5_2000.pdf). [Cars.com](https://www.cars.com/research/mazda-mx_5_miata-2000/specs/5372) confirms $695 and $995.

Three cells need a word.

- **Fog lights and Appearance Package on the Special Edition.** Mazda's brochure, printed in January 2000, calls both optional ([brochure](https://www.auto-brochures.com/makes/Mazda/MX-5/Mazda_US%20MX-5_2000.pdf)). [Consumer Guide](https://consumerguide.com/used/1999-05-mazda-miata/) in March and [Moss](https://mossmiata.com/miata-2000) count them as included. We lean toward standard on the cars as sold, because the brochure came before the March change. A car without them is unusual, not false.
- **ABS.** Mazda's brochure offers it on the Special Edition, so the "Not Available" at [Cars.com](https://www.cars.com/research/mazda-mx_5_miata-2000/specs/5375/) does not hold. For the LS the price table is the best evidence, and [Redline](https://redlineautoparts.com/blog/nb-miata-buyers-guide-1999to2005) stands alone in offering it on the Base.
- **Hardtop.** The [price table](https://consumerguide.com/used/1999-05-mazda-miata/) asks for an option package and excludes the "Sport" package. No 2000 package has that name; it probably means the Suspension Package.

The Suspension Package put Bilstein shocks and a tower brace on both versions, and added the Torsen, 15-inch wheels with locks and 195/50VR15 tires on the Base ([Cars.com](https://www.cars.com/research/mazda-mx_5_miata-2000/specs/5371)). The Special Edition had neither the shocks nor the brace ([Redline](https://redlineautoparts.com/blog/nb-miata-buyers-guide-1999to2005)).

### What a Special Edition sticker should add up to

| Equipment | Total with delivery |
|---|---|
| no options | **$25,505** |
| ABS | $26,055 |
| hardtop | $27,005 |
| ABS and hardtop | $27,555 |

These are our sums from the prices above, before tax and dealer extras. Fog lights or an Appearance Package charged separately would raise them.

## Eight paint codes, and 23E is the one that matters

| Code | Color | Versions | How sure |
|---|---|---|---|
| SU | Classic Red | Base, LS | two sellers agree |
| PT | White | Base, LS | two sellers agree |
| PZ | Brilliant Black | Base, LS | two sellers agree |
| 2K or 12K | Twilight Blue Mica | Base, LS | sellers differ; read the label |
| 18G | Highlight Silver Metallic | Base, LS | two sellers agree |
| 18J | Emerald Mica | Base, LS | two sellers agree on the code; one calls it Grace Green Mica |
| 18K | Evolution Orange Mica | Base, LS | two sellers agree |
| **23E** | Mahogany Mica | **Special Edition only** | Moss, and PaintScratch for the code |

Sources: [Moss](https://mossmiata.com/miata-2000), [AutomotiveTouchup](https://automotivetouchup.com/touch-up-paint/mazda/2000/mx5-miata), [PaintScratch](https://www.paintscratch.com/colors/mazda/mahoghany-metallic-23e). Moss does not say outright that every regular color came on both versions. AutomotiveTouchup also lists colors that Moss does not have for 2000, such as Sunlight Silver 22V, so do not use its list as the color chart. It says the code can also be on the firewall.

Interiors help as a second sign: black cloth and a black vinyl top on the Base, tan leather and a tan vinyl top on the LS, beige throughout on the Special Edition ([Moss](https://mossmiata.com/miata-2000)). Mazda's release calls that last color parchment.

## Real cars show how little the VIN gives away

Equipment and colors are what the seller or site wrote, read on December 30, 2026. Listings disappear, so some links will stop working.

| VIN | Version and transmission | Colors | Equipment named | Source |
|---|---|---|---|---|
| JM1NB3536Y0xxxxxx | SE, 6-speed | Mahogany, beige leather | Torsen, Bose, cruise, Nardi wood wheel, polished wheels | [ClassicCars.com](https://classiccars.com/listings/view/1551971/2000-mazda-miata-for-sale-in-manitowoc-wisconsin-54220) |
| JM1NB3532Y0xxxxxx | SE, 6-speed | Mahogany, light tan leather | hardtop, limited-slip, Bose, cruise | [ClassicCars.com](https://classiccars.com/listings/view/2099452/2000-mazda-mx-5-miata-for-sale-in-clarksville-virginia-23927-2528) |
| JM1NB3539Y0xxxxxx | SE, manual | Mahogany, tan leather | fog lights, Bose, wind deflector, polished wheels | [ClassicCars.com](https://classiccars.com/listings/view/1767484/2000-mazda-miata-for-sale-in-kentwood-michigan-49512) |
| JM1NB353XY0xxxxxx | SE, 6-speed | Mahogany, beige leather and top | Torsen, Bose, power locks; coilovers, bars and brace added later | [ClassicCars.com](https://classiccars.com/listings/view/1507925/2000-mazda-miata-for-sale-in-manheim-pennsylvania-17545) |
| JM1NB3530Y0xxxxxx | SE, 6-speed | Mahogany, beige leather | turbo kit, roll bar and shocks added later | [ClassicCars.com](https://classiccars.com/listings/view/1203741) |
| JM1NB3531Y0xxxxxx | SE, 6-speed | Mahogany, beige | limited-slip, Bose, fog lights | [Hypercars](https://hypercars.io/listing/1873804) |
| JM1NB3535Y0xxxxxx | SE, 6-speed | Mahogany, beige leather | body-color hardtop, limited-slip, Bose | [Hypercars](https://hypercars.io/listing/101191) |
| JM1NB3531Y0xxxxxx | LS, 5-speed | Emerald, tan leather | Torsen, Bilstein, fog lights, Bose, cruise | [ClassicCars.com](https://classiccars.com/listings/view/2091334/2000-mazda-mx-5-miata-for-sale-in-sonoma-california-95476) |
| JM1NB3533Y0xxxxxx | LS, automatic | Classic Red, tan leather and top | Bose, cruise, windscreen | [ClassicCars.com](https://classiccars.com/listings/view/1685169/2000-mazda-miata-for-sale-in-mankato-minnesota-56001) |
| JM1NB3539Y0xxxxxx | LS, manual | black, tan | none listed | [Hagerty](https://www.hagerty.com/marketplace/classified/2000-mazda-mx-5-miata/9db98616-958b-47d4-a59c-22aefd51eb55) |
| JM1NB3532Y0xxxxxx | Base, automatic | Classic Red, black | CD, alloy wheels (Cars.com) | [CarGurus](https://www.cargurus.com/Cars/l-Used-2000-Mazda-MX-5-Miata-Base-t24124), [Cars.com](https://www.cars.com/shopping/mazda-mx_5_miata-2000/seattle-wa/) |
| JM1NB3533Y0xxxxxx | Base, manual | white, black | CD, alloy wheels | [Cars.com](https://www.cars.com/shopping/mazda-mx_5_miata-2000/seattle-wa/) |
| JM1NB3530Y0xxxxxx | disputed, "6-speed" | green and black | called SE on one site, LS on the other | [Cars.com](https://www.cars.com/vehicledetail/dec555d8-7036-447f-823e-9ed4c114ffd4/), [CarGurus](https://www.cargurus.com/Cars/l-Used-2000-Mazda-MX-5-Miata-c5691) |

Compare the 6-speed Special Edition and the 5-speed LS that both read JM1NB3531Y0: the first eleven characters are the same, the cars are not. The last row is the kind of listing to walk into with questions, since green is not a factory Special Edition color. Of the ten Special Edition listings that opened, two name a hardtop, two name fog lights and none names ABS. Silence in a listing does not mean that the item is missing.

## A real Special Edition agrees with itself in five places

Do these in order; the first two take a minute.

1. **Door label:** paint code 23E, and a VIN equal to the dash plate.
2. **Trim:** parchment top and leather; Nardi wood wheel, shift knob and brake lever; white gauges with chrome rings; chrome inner handles; stainless scuff plates; polished 15-inch wheels ([Mazda release](https://www.theautochannel.com/news/press/date/20000306/press009555.html)); an oval badge on the front fender ([Mazda brochure](https://www.auto-brochures.com/makes/Mazda/MX-5/Mazda_US%20MX-5_2000.pdf)).
3. **Transmission:** six forward gears, counted on a drive and not just on the knob.
4. **Transmission marking:** it had to carry the car's full VIN; a short form of at least the last eight characters was allowed only to makers who already used one on October 24, 1984 ([49 CFR 541.5, 1999](https://www.govinfo.gov/content/pkg/CFR-1999-title49-vol5/pdf/CFR-1999-title49-vol5-sec541-5.pdf)). A different number means another car's transmission. The exact spot is not documented, and a missing label is not proof by itself.
5. **Rear axle:** Torsen with a **3.9** ratio, where a 5-speed Torsen car has 4.3 ([Redline](https://www.redlineautoparts.com/blog/miata-torsen-buyers-guide)).

| What you find | Most likely |
|---|---|
| 23E, Mahogany, parchment, 6-speed, 3.9 | a real Special Edition |
| 23E on the label, another color on the body | a Special Edition that was repainted |
| Mahogany body, another code on the label | a Base or LS that was repainted |
| 6-speed, other paint code, black or tan trim | a swapped transmission or a mistaken listing |
| 6-speed with a 4.3 axle | transmission or differential changed |
| 23E and parchment, but five gears or an automatic | a Special Edition whose transmission was replaced; only [Jalopnik](https://jalopnik.com/your-guide-to-every-special-edition-mazda-miata-ever-so-1675339097) says an automatic was optional |
| 6-speed and an X in tenth place | a **1999** car; the 10th Anniversary Edition had a factory 6-speed ([Jalopnik](https://jalopnik.com/your-guide-to-every-special-edition-mazda-miata-ever-so-1675339097)) |

These verdicts are our reasoning from the version list and color table. The strongest single item is the paint code on an undamaged door label, because trim, badge and gearbox can all be bolted on.

**Counting the axle ratio** needs no parts removed. With the car safely on stands and chocked and the transmission in neutral, mark the driveshaft and turn both rear wheels together exactly ten times. The shaft turns about 39 times with a 3.9, 41 with a 4.1 and 43 with a 4.3. That is our arithmetic, not a Mazda procedure.

## Every other option has a sign you can check

| Item | What confirms it | What does not |
|---|---|---|
| Torsen | worm gears seen through the filler hole; spider gears mean open ([MX-5 Owners Club](https://forum.mx5oc.co.uk/t/lsd-or-not/69677), a 1998 car) | spinning a raised wheel; the outside of the housing ([MX-5 Owners Club](https://forum.mx5oc.co.uk/t/differential-type/119669)) |
| Suspension Package | "Hard-S" on the passenger door jamb, plus Bilstein shocks ([Redline](https://www.redlineautoparts.com/blog/miata-torsen-buyers-guide)) | Bilsteins or a tower brace alone; both can be added |
| ABS | hydraulic unit with brake lines under the hood, and a warning light that comes on with the ignition and goes out (general knowledge) | a light that stays dark |
| Bose | 20-amp AUDIO fuse in position 15 of the cabin fuse block ([wiring booklet](https://mellens.net/mazda/mazda_miata_extra_manual/2000_wiring.pdf)) | the radio's face; radios get replaced |
| Power locks | locking the driver's door also locks the passenger's ([wiring booklet](https://mellens.net/mazda/mazda_miata_extra_manual/2000_wiring.pdf)) | a remote: the booklet draws no receiver, so it was probably added |
| Cruise control | its switches, and a test drive | the version: a Base could have it in the [Convenience Package](https://mossmiata.com/miata-2000) |
| Fog lights | lamps in the bumper and a working dash switch | the lamps alone; kits exist |
| Appearance Package | front air dam, side sills and rear mud guards together ([Moss](https://mossmiata.com/miata-2000)) | mud guards alone; they were a $125 option on the Base |
| Hardtop | the original sticker or invoice | body color; tops change cars and get painted |

A parts counter can also help with the differential. For 2000, the gear case is MM03-27-200 with limited slip and M071-27-231 without ([MazdaPartsNow](https://mazdapartsnow.com/oem-2000-mazda-miata-differential)). The page does not mention the 6-speed car. Those parts are inside, so the numbers are for ordering, not for a quick look.

## The car's own papers beat every VIN service

| Rank | Way | Cost | What to expect for a 2000 Miata |
|---|---|---|---|
| 1 | sticker, invoice or brochure from the car, an earlier owner or the first dealer | not stated | the only real proof, if it survived |
| 2 | the car: labels, trim, gears, as above | free | proves what is there now |
| 3 | Mazda USA, [online form](https://portal.mazdausa.com/m176/MusaWeb/emailMazda.action) | not stated | not confirmed; one 1999 owner reportedly got options and original price ([forum.miata.net](https://forum.miata.net/vb/archive/index.php/t-80363.html), seen only in a search result) |
| 4 | Mazda dealer, parts or service desk | not stated | perhaps an equipment list; what it contains varies ([CarWhere](https://www.carwhere.com/guides/build-sheet-by-vin)) |
| 5 | [ClearVin](https://www.clearvin.com/en/window-sticker/mazda/) | $8.99 | doubtful; says you pay nothing if none is found |
| 6 | [CarWhere](https://www.carwhere.com/guides/build-documents-by-brand) build sheet | $9.99 | a reconstruction; charged only if detailed data is found |
| 7 | VIN Analytics | $9.99 | may be a replica ([CarCheckerVIN](https://www.carcheckervin.com/mazda-window-sticker-by-vin)) |
| 8 | [iSeeCars](https://www.iseecars.com/window-sticker/mazda), MonroneyLabels.com | $9.99 each | no: Mazda from 2004 only (the second per [CarCheckerVIN](https://www.carcheckervin.com/mazda-window-sticker-by-vin)) |
| 9 | [ForCar](https://forcar.org/window-sticker/mazda/) | free plan | no: rebuilt from the VIN and from EPA and NHTSA data |

We entered no VIN anywhere, so coverage is what the sites say. Write to Mazda USA first, and ask for "factory options and original MSRP" and not only for a sticker. Look in the glove box and seat pockets too; owners of newer Mazdas have found stickers there ([Mazdas247](https://mazdas247.com/forum/goto/post?id=6715769)).

[Carfax](https://www.carfax.com/vehicle-history-reports/) is useful for accidents, title and mileage, at $49.99 in November 2026 ([CarWhere](https://www.carwhere.com/guides/cheaper-than-carfax)). It is not a source for equipment: Carfax itself says its data may not match a car's trim or options, in a search result ([Carfax support](https://support.carfax.com/article/my-car-has-different-options-or-trim-level)).

If a seller shows a sticker, add it up against the tables above. A box with government crash ratings means a modern rebuild, because those were added to stickers only from September 2007 ([Wikipedia](https://en.wikipedia.org/wiki/Monroney_sticker)). Reproductions are sold openly, one for a "90's Miata" at $39.95 ([Restomod Ninja](https://restomod.ninja/product/usdm-90s-mazda-miata-msrp-sheet/)). No genuine 2000 Miata sticker was found to compare with.

## Abroad, the number can show the transmission

| Market | How it starts | What differs |
|---|---|---|
| Canada | JM1, as in the US | the VIN alone does not show where the car was sold new (our reading) |
| UK and Europe | JMZNB18, then P (1.8) or 6 (1.6), then 2 (5-speed), 5 (automatic) or 6 (6-speed) | no check digit and no model year, so the US rules above do not apply |
| Japan | type and serial, such as NB8C-xxxxxx for the 1.8 | a short frame number that US decoders cannot read; the written form was seen on first-generation cars |
| Australia | JM0NB30P | seen on 2001-2005 cars, in search results only |

Sources: [I.L. Motorsport](https://www.ilmotorsport.de/shop/documents/7384_6178054723892.pdf) for Canada and Europe, checked against a [British owners' list](https://forum.mx5oc.co.uk/t/uk-vin-numbers-decoded/16153); [221616.com](https://221616.com/catalog/mazda/roadster/199801_200508/2502181/) and [MX-5 Owners Club](https://forum.mx5oc.co.uk/t/vin-decoding/101100?page=3) for Japan; Classic.com for Australia, without a link because its addresses hold full VINs.

## How to read this guide

Everything refers to US 2000 cars unless a year or country is named. "Seen only in a search result" means the page itself was not opened. Legal texts marked 1999 are the rules in force around the time the cars were built; the others are later or current versions. Counts of cars are ours. We left out full VINs, and links that contain one.

Not found: Mazda's VIN filing for 2000, official serial limits, a list of Special Edition serials, build dates matched to serials, option and interior codes, the 2000 emission family, and a picture of any original label or window sticker.

## What to do with all this

Use the VIN for what it is good at: check the ninth digit, match the dash, door label and title, and run the free recall search at [NHTSA](https://www.nhtsa.gov/recalls). Then put the decoder away and photograph four things: the driver's door label, the passenger door sticker, the label under the hood, and any VIN label on the transmission. Those four pictures answer more than every paid report in this guide, and they fade or get painted over, so take them now. If you own a Special Edition, keep them with the original sticker or invoice; that file is what lets the next buyer believe you.
