# SPDX-License-Identifier: MIT
import os

# Golden Car Diffuser: car class. One 10g hanging bottle:
# 8g diffuser base + 2g fragrance (20%, 40 drops).
RECIPE = (
    "Golden Car Diffuser, a J'adore-inspired car diffuser for one "
    "small 10g hanging bottle: pour 8g diffuser base into the "
    "bottle, then count in 2g fragrance oils (20%, 40 drops) base "
    "first: musk 4, vanilla 4, cedar 2, blackberry 2; then heart: "
    "jasmine 4, lily-of-the-valley 2, tuberose 2, freesia 2, rose "
    "4, orchid 2, plum 2, violet 2; then top last: pear 4, melon "
    "2, magnolia 2, peach 2, mandarin 2, bergamot 2. Swirl 1 "
    "minute, fit the wooden cap and cord. Rest cool and dark 7 "
    "days; sniff-test day 3, jasmine should bloom first. Hang from "
    "the mirror, tilt 5 seconds weekly to wet the cap, dab wrists "
    "too: pear sparkles, jasmine-rose blooms, musk-vanilla-cedar "
    "trails 6-8 hours in the car. Patch test a drop on your inner "
    "forearm, wait 24 hours, skip broken skin, wash off if it "
    "itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
