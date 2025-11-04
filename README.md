# Pişti – AI vs Player (Pygame)

A simple implementation of the classic Turkish card game “Pişti,” built with Python and Pygame. Play against a basic AI, capture the table with matching ranks or Jacks, and try to maximize your score based on Pişti rules.

> Note: In-game messages and variable names in the source are Turkish, but this README explains everything in English.

---

## Features

- 52-card deck with Unicode suits (♠️ ♥️ ♦️ ♣️)
- Player vs AI turn-based play
- Pişti detection (capture when exactly one card on the table matches your played rank)
- Jack captures the entire table
- Scoring based on classic Pişti rules (incl. 10♦ and 2♣ bonuses)
- Simple AI with heuristic-based decisions
- Minimal, readable code in a single file

---

## Requirements

- Python 3.8+ (3.10+ recommended)
- Pygame

Install Pygame:
bash
pip install pygame


---

## How to Run

1. Save the game code to a file, e.g. pisti.py.
2. Run:
bash
python pisti.py


The game window (900×650) will open.

---

## How to Play

- Your hand is displayed at the bottom.
- The top card on the table (pile) is shown in the center.
- Left-click one of your cards to play it.
- After your move, the AI immediately plays.

Dealing:
- The game starts with 4 cards to the table (face-up), 4 to you, and 4 to the AI.
- When both hands are empty and the deck still has at least 8 cards, a new round of 4 cards each is dealt on your next click.

End of Game:
- When the deck is empty and both hands are empty, any remaining cards on the table go to the last player who captured.
- Final scores are calculated and shown at the top-right.

---

## Rules Implemented

Capturing:
- If you play a card whose rank matches the top card on the table, you capture all cards on the table.
- If you play a Jack (J), you capture all cards on the table regardless of the top card.
- Pişti: If you capture when there is exactly one card on the table (i.e., your card’s rank matches that single top card), it’s a Pişti.

Scoring:
- Most cards: +3 points to whoever collected the most cards.
- Each Ace (A): +1 point.
- Each Jack (J): +1 point.
- 10 of Diamonds (10♦): +3 points.
- 2 of Clubs (2♣): +2 points.
- Each Pişti: +10 points.

Tie cases:
- If both players collect the same number of cards, no one gets the +3 “most cards” bonus.

---

## Controls and UI

- Left-click on a card in your hand to play it.
- Status texts (e.g., “New cards dealt.”, capture messages) appear in the upper-left.
- The current pile count and deck count are shown top-left.
- The final score is displayed top-right when the game ends.

---

## AI Strategy (Overview)

The AI follows a simple heuristic:
1. If it can capture by matching the top card’s rank, it does so.
2. Else, if it has a Jack, it plays the Jack to capture.
3. Otherwise, it discards:
   - It preserves “valuable” cards (A, J, 10♦, 2♣) if possible.
   - From non-valuable candidates, it discards a card whose rank has appeared most often so far (based on seen ranks), to reduce the chance of giving you an easy capture later.

This is intentionally lightweight and can be improved.

---

## Fonts and Unicode Notes

- The code uses segoe ui symbol to render suits. On systems without this font, Pygame will pick a fallback. If suits don’t render correctly:
  - Try changing the font in code to a Unicode-capable one available on your system (e.g., “Noto Sans Symbols”, “DejaVu Sans”, “Arial Unicode MS”).
  - Alternatively, replace suit symbols with simple ASCII (e.g., S, H, D, C).

---

## File Structure

- Single file script (e.g., pisti.py).
- No external assets required.

---

## Known Limitations / TODO

- Suits rendering depends on installed fonts.
- AI is basic; it doesn’t simulate future outcomes or track precise card counts.
- No settings menu (e.g., to change font, speed, or window size) — adjust constants in the code if needed.

---

## Customization

You can tweak these constants at the top of the file:
- Window size: GENISLIK, YUKSEKLIK
- Card size: KART_GEN, KART_YUK
- Fonts: FONT, BUYUK_FONT
- Frame rate: controlled with SAAT.tick(30)

---

## License

Add your preferred license here (e.g., MIT). If omitted, the project remains unlicensed by default.

---

## Acknowledgments

- Built with [Pygame](https://www.pygame.org/).
- Inspired by the traditional Turkish card game Pişti.

Enjoy playing!