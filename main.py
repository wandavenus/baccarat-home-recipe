"""Baccarat Rouge 540: Write the Home Recipe (make.fun).

Brief: one short DIY recipe, at most 1000 characters, recreating the
scent from its public notes -- saffron and jasmine on top, amberwood
and ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan
and oakmoss in the base. A good entry gives materials and where to
find them, proportions in drops or millilitres, the order of mixing,
a dilution to wearable strength, a maceration time, and plain notes
on applying and storing. It must be an original inspired-by blend,
never a claimed copy of the commercial formula.

Design choices, and the drafts they replaced:

- First draft used raw drops of undiluted absolutes. Cut: a home
  reader cannot dose oakmoss or safraleine by the drop repeatably,
  and the proportions did not add up to a stated final strength.
  Pre-diluting the two powders (ambroxan, ethyl maltol) to 10% and
  measuring everything in millilitres makes the recipe mixable with
  pipettes alone, no scale required after the first step.
- Ethyl maltol carries the sugar-cane sweetness; it is the standard
  home-perfumery stand-in and dissolves cleanly in alcohol, unlike
  actual sugar, which one discarded draft literally suggested.
- Iso E Super stands in for the amberwood heart because true
  amberwood accords vary wildly between suppliers, while Iso E Super
  is cheap, everywhere, and gives the same dry woody radiance.
- Order matters and is stated: heavy base materials first so the
  powders fully dissolve, heart next, volatile saffron and jasmine
  last so they are not sitting open while you measure.
- Maceration of 3-4 weeks suits a blend this heavy in ambroxan and
  resins; a one-week draft was cut as unrealistic for the base to
  round out. The patch-test note stays because oakmoss and saffron
  materials are known sensitisers at careless doses.
- The title names it an original inspired-by blend in the first
  sentence, so no reader mistakes it for the house formula.
"""

RECIPE = (
    "Amber Saffron - an original home blend inspired by Baccarat Rouge "
    "540's public notes, not the commercial formula. Makes 10 ml.\n"
    "Materials (perfumery suppliers/Amazon): ambroxan, ethyl maltol, "
    "safraleine or saffron tincture, jasmine absolute, Iso E Super "
    "(amberwood feel), ambergris accord, cedarwood oil, fir balsam and "
    "oakmoss absolutes, perfumer's alcohol, pipettes, atomiser.\n"
    "Pre-dilute ambroxan and ethyl maltol to 10% in alcohol. Into the "
    "bottle, in order: 3.0 ml ambroxan 10%, 1.2 ml ethyl maltol 10%, "
    "0.1 ml oakmoss 10%, 0.2 ml fir balsam 10%, 0.3 ml cedarwood, "
    "1.0 ml Iso E Super, 0.3 ml ambergris accord, then the top notes: "
    "0.4 ml safraleine 1%, 0.5 ml jasmine 10%. Top up to 10 ml with "
    "perfumer's alcohol (about 18% strength), cap and shake.\n"
    "Macerate 3-4 weeks somewhere dark, shaking daily the first week, "
    "until the saffron-jasmine sparkle melts into the amber "
    "base. Wear 2 sprays on pulse points; do not rub. Store cool and "
    "dark, and patch-test first - oakmoss and saffron can sensitise."
)


def main() -> None:
    # Mirror the sealed gate locally: UTF-8 text, 1..1000 characters.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "entry must not be only white space"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
