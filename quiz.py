import json, random
from pathlib import Path
cards = json.loads(Path(__file__).with_name('cards.json').read_text())
if __name__ == '__main__':
    random.shuffle(cards)
    score = 0
    for question, answer, exercise in cards:
        input(question+'  [Enter to reveal]')
        print(answer, exercise, sep='\n')
        score += input('Explained and demonstrated? [y/N] ').lower() == 'y'
    print(score, 'of', len(cards))
