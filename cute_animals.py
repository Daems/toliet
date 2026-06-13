#!/usr/bin/env python3
import random
import sys

ANIMALS = {
    "cat": {
        "art": r"""
  /\_____/\
 (  o   o  )
  ==  ^  ==
    )   (
   (     )
  ( (   ) )
 (__(_____)__)
""",
        "sound": "Meow~",
    },
    "bunny": {
        "art": r"""
  () ()
  (* *)
  ('.')
  (>o<)
  (   )
""",
        "sound": "Squeak!",
    },
    "dog": {
        "art": r"""
  / \__
 (    @\___
 /         O
/   (_____/
/_____/   U
""",
        "sound": "Woof woof!",
    },
    "penguin": {
        "art": r"""
    _~_
   (o o)
  /|=O=|\
 / |   | \
   |___|
   [   ]
  /|   |\
""",
        "sound": "Squawk!",
    },
    "bear": {
        "art": r"""
  _     _
 ( \   / )
  \ \_/ /
  / ^ ^ \
 (  (o)  )
  \ === /
   '---'
""",
        "sound": "Growl~",
    },
    "duck": {
        "art": r"""
    _
.-( 0)>
 \  (
  `--'
""",
        "sound": "Quack quack!",
    },
    "frog": {
        "art": r"""
   @..@
  (----)
 ( >__< )
 ^^    ^^
""",
        "sound": "Ribbit!",
    },
}


def show_animal(name):
    animal = ANIMALS[name]
    print(animal["art"])
    print(f'  "{animal["sound"]}"')
    print()


def main():
    if len(sys.argv) > 1:
        name = sys.argv[1].lower()
        if name in ANIMALS:
            show_animal(name)
        else:
            print(f"Unknown animal '{name}'. Available: {', '.join(ANIMALS)}")
    else:
        name = random.choice(list(ANIMALS.keys()))
        print(f"  ~~ {name.upper()} ~~")
        show_animal(name)
        print(f"Run with a name to pick one: {', '.join(ANIMALS)}")


if __name__ == "__main__":
    main()
