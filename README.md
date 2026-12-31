# Check Engine

Your cars as galaxies: every star is a problem, a cause, a fix, a part or a fault code. Click one to see what causes it and how to fix it. Works in any browser, on phones and PCs.

## Make your own garage

1. Fork this repository. In the fork, open **Settings**: under **General** switch on **Issues**, under **Pages** set the source to **GitHub Actions**. Then open **Actions**, allow workflows and run **Website** once. Your garage is at `https://<your name>.github.io/<repository>/`.
2. On the PC that will do the research, install Git, Python 3.10 or newer, [GitHub's `gh`](https://cli.github.com) and [Claude Code](https://code.claude.com/docs/en/setup). Sign in with `gh auth login` and `claude auth login`.
3. Clone your fork, run `gh repo set-default <your name>/<repository>`, then `gh label create car`, `gh label create researching`, `gh label create checking`, `gh label create failed` and `gh label create remove`.
4. Run `python research.py --watch` and leave it open.

Now press **Research this car** in your garage from anywhere. The PC picks it up, and the car appears when it is done. **Remove** on a car takes it out again, with the PC on or off; its research stays in the git history. Without the website: `python research.py "2016 Honda Accord 2.4, USA"`.

## Good to know

- **It is a big job.** Expect hours per car. It uses your own Claude account and its limits, and waits when a limit is reached. If usage credits are switched on, it can go on at extra cost.
- **Only you can start research or remove a car** in your garage. Requests from other people are ignored.
- **All sounds are made by the app itself** (`kit/sound.js`). The speaker button holds the volume and turns them off.
- **Requests and cars are public.** Leave out your VIN and plate. The VIN lookup sends only the first 11 characters to NHTSA, the US road safety agency.
- **Claude is locked in** while it researches: it can write only in that car's work folder and run two scripts of this project.
- **This is not a mechanic.** Entries are written by AI from public sources and can be wrong. Check anything that matters for safety, and check recalls by VIN at [nhtsa.gov/recalls](https://www.nhtsa.gov/recalls).

Not affiliated with any car maker or with Anthropic.

## For developers

`python garage_site.py` builds the site into `_site/`. `python research.py --test` checks the safety rules. Each car is `cars/<name>/car.json` plus `entries/*.json`.
