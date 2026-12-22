#!/usr/bin/env python3
"""
A small flag planted in flannel.

Most excuses for wearing pajamas in public lean on laziness:
the snooze button won, the laundry lost, the mirror never
got a vote. This one takes the opposite road entirely. The
speaker is not underdressed by accident or exhaustion; the
speaker is overdressed in commitment, if anything, and the
competition is a child who has not yet learned embarrassment.

That inversion is where the laugh lives. Pajama Day at an
elementary school is supposed to be a tiny, sanctioned
rebellion: slippers in the hallway, a stuffed animal granted
desk privileges, a teacher pretending this is all perfectly
normal. For a seven-year-old, showing up in pajamas costs
nothing and pays out in pure triumph. For a grown adult,
the same outfit at drop-off, at the office, or on the bus
costs dignity in several currencies at once.

So the excuse frames dignity as a contest the adult refuses
to lose. "Out-commit" does the heavy lifting: it borrows the
language of athletes, founders, and overachievers, then
applies it to a parent standing in cartoon-print pants.
The word suggests this is not surrender but strategy, not
forgetfulness but follow-through, as if there were a trophy
for Most Thoroughly Dressed For Bed In A Public Place.

There is also a quiet tenderness underneath the bravado.
Parents spend years modeling courage for their kids: try
the hard thing, do not flinch at being seen, finish what
you start. Here the lesson boomerangs. The daughter has
committed completely, head to toe, probably with matching
socks, and the parent realizes the example now runs uphill.
Backing out into jeans would be the real defeat, because
the child would notice, and children keep receipts forever.

The specific age matters too. Seven is old enough to have
opinions about fairness and young enough to believe a theme
day is a binding contract. A teenager would be mortified;
a toddler would not care. Seven is the exact age where
Pajama Day is sacred law, and where a parent breaking that
law would be remembered at family dinners for a decade.

Structurally the line is a confession followed by a vow.
The first half explains the situation plainly, almost
sheepishly. The second half refuses to apologize for it.
That pivot, from explanation to defiance, mirrors how the
morning probably went: a reasonable adult plan, a small
person in footie pajamas asking one devastating question,
and then a grown-up changing clothes out of pure pride.

It also works because almost everyone has been out-committed
by a child at some point: the kid who wore the superhero
cape to the grocery store for a month, the kid who insisted
the dog needed a birthday cake, the kid whose Halloween
costume had a stricter dress code than a wedding. Adults
like to think they set the standards. Children, unbothered
and absolute, set them higher and dare us to keep up.

Finally, the line leaves the best image unstated. We never
see the pajamas themselves. They might be tasteful plaid.
They might have dinosaurs. The reader fills in the worst,
funniest version, and the parent's straight-faced resolve
makes that imagined outfit even better. Restraint, here,
is the garnish on a very silly plate of flannel.
"""

import os

# The single sentence this program exists to deliver.
# It is kept as one plain string so nothing can drift:
# no template, no formatting, no clever assembly that
# might introduce a stray space or a curly apostrophe.
# Think of it as the outfit laid out the night before:
# chosen once, folded neatly, and worn without a single
# morning-of negotiation in front of the mirror. A parent
# who starts editing at the door has already lost to the
# seven-year-old, who decided yesterday and slept in the
# decision, literally, which is the deepest commitment of all.
ENTRY_TEXT = "It's Pajama Day at my daughter's school, and I'm not letting a seven-year-old out-commit me."


def output_path():
    # The grader hands us a directory through the environment.
    # When that variable is missing, fall back to the current
    # directory so a plain local run still produces the file.
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(directory, "entry.txt")


def main():
    # Guard the one-line promise: if the sentence ever grows
    # past the limit, fail loudly instead of writing a dud.
    assert len(ENTRY_TEXT) <= 200, len(ENTRY_TEXT)
    assert "\n" not in ENTRY_TEXT
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
