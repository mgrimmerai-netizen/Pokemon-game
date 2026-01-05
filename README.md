# Pokemon Retro Mini Game

This is a tiny, text-based homage to classic Pokemon adventures. Move your trainer around a small overworld filled with tall grass. When you step into grass you may encounter one of five wild Pokemon and battle them with your Pikachu.

## Requirements
- Python 3.9+

## Running the game
1. Open a terminal in this folder.
2. Run the game:
   ```bash
   python game.py
   ```
3. Use **W A S D** to move and **q** to quit. When a battle begins, choose an action number to fight or use a potion.

## Notes
- The overworld uses `.` for clear paths, `#` for tall grass, and `P` to show the player.
- Potions fully restore some HP. Losing a battle sends you back with Pikachu healed so you can keep exploring.
