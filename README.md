# Inspired-by Santal 33 — a precise 50 g formula card

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rayarvan77/santal33-formula-card-20261223/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rayarvan77/santal33-formula-card-20261223/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Built for the [make.fun](https://make.fun) bounty
[Kitchen Perfumery: The Inspired-by Santal 33 Formula](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2).

## The idea

Santal 33 reads as dry sandalwood wrapped in worn leather, with a green,
spicy cardamom spark on top and a powdery iris-violet heart that keeps the
woods from turning harsh. This entry treats that structure like a bench
formula rather than a vibe: every ingredient is weighed in grams on a
0.01 g scale, grouped into top, heart and base, and the concentrate is
diluted at exactly 20 percent into perfumer's alcohol — a true eau de
parfum strength, strong enough for the leathery dry-down to project without
the ambroxan turning scratchy.

## Why the proportions lean the way they do

- The base carries 8.20 g of the 10.00 g concentrate. That heaviness is the
  point: sandalwood replacer, Iso E Super and ambroxan form the long,
  skin-close trail the original is famous for.
- Virginia cedarwood dries the sandalwood out, so the blend smells like
  pencil shavings and suede instead of creamy dessert wood.
- Cypriol stands in for the papyrus note, adding an earthy, slightly smoky
  roughness between the heart and the base.
- Orris butter and diluted violet leaf are kept small. A little powder
  civilises the leather; a lot would turn the whole thing into face cream.
- Cardamom, bergamot FCF and black pepper total only 0.60 g — a bright
  first fifteen minutes, then they hand over to the woods. The bergamot is
  the FCF (furanocoumarin-free) grade so the top note does not add a
  phototoxicity worry on sun-exposed skin.
- The leather accord is an IBQ-style material at 10 percent dilution, dosed
  at 0.40 g: enough for a suede impression, not so much that it smells like
  a shoe shop.

## Running it

`python3 main.py` renders the formula card, asserts that the concentrate is
exactly 10.00 g, the batch exactly 50.00 g and the dilution exactly
20 percent, checks the card fits the 1000-character limit, writes it to
`/output/entry.txt` and prints it. Python 3.13 standard library only, fully
deterministic, no network.

## Making the perfume

Weigh base, heart, then top into a glass beaker, stir, add the alcohol,
stir again and funnel into a dark glass spray bottle. Macerate three weeks
in a cool dark cupboard with a gentle shake every few days, then rest the
bottle 48 hours in the fridge before the first spray.

## Safety

Patch-test one spray on the inner forearm and wait 24 hours before wearing
it properly; stop if redness or itching appears. Keep away from eyes,
broken skin and open flame — the alcohol base is flammable. Not for
children, and check each raw material's own usage limits before scaling up.

## License

MIT — see `LICENSE`.
