import argparse
from flashcards import create_flashcards, ask_flashcards, expand
from start_screen import start_screen

parser = argparse.ArgumentParser(description='Flashcards program')
group = parser.add_mutually_exclusive_group()

group.add_argument('-c', '--create', type=str, help='Create a new json with flashcards')
group.add_argument('-a', '--ask', type=str, help='Begin to ask the flashcards in the json')
group.add_argument('-e', '--expand', type=str, help='Add questions in a json file with existing flashcards')

args = parser.parse_args()

if not (args.create or args.ask or args.expand):
    start_screen()

elif args.expand:
    expand(args.expand)
elif args.create:
    create_flashcards(file=args.create)
elif args.ask:
    ask_flashcards(args.ask)
