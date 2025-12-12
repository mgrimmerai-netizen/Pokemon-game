import os
import random
import sys
from dataclasses import dataclass
from typing import List

# Simple retro-inspired Pokemon encounter demo

@dataclass
class Pokemon:
    name: str
    max_hp: int
    attack: int
    defense: int
    hp: int

    def is_fainted(self) -> bool:
        return self.hp <= 0

    def take_damage(self, amount: int) -> int:
        damage = max(1, amount - self.defense)
        self.hp = max(0, self.hp - damage)
        return damage

    def heal_full(self) -> None:
        self.hp = self.max_hp


class Player:
    def __init__(self, grid_size: int) -> None:
        self.row = grid_size // 2
        self.col = grid_size // 2
        self.grid_size = grid_size
        self.team = Pokemon("Pikachu", max_hp=25, attack=8, defense=2, hp=25)
        self.potions = 3

    def move(self, direction: str) -> None:
        if direction == "w" and self.row > 0:
            self.row -= 1
        elif direction == "s" and self.row < self.grid_size - 1:
            self.row += 1
        elif direction == "a" and self.col > 0:
            self.col -= 1
        elif direction == "d" and self.col < self.grid_size - 1:
            self.col += 1


class World:
    def __init__(self, size: int = 9) -> None:
        self.size = size
        self.grass_tiles = set()
        self._populate_grass()

    def _populate_grass(self) -> None:
        tiles = [(r, c) for r in range(self.size) for c in range(self.size)]
        random.shuffle(tiles)
        for r, c in tiles[: self.size + 5]:
            self.grass_tiles.add((r, c))

    def display(self, player: Player) -> None:
        os.system("clear")
        print("Retro Pokemon Micro Adventure")
        print("Use WASD to move, q to quit. Step into grass to find Pokemon!\n")
        for r in range(self.size):
            row_cells: List[str] = []
            for c in range(self.size):
                if (r, c) == (player.row, player.col):
                    row_cells.append("P")
                elif (r, c) in self.grass_tiles:
                    row_cells.append("#")
                else:
                    row_cells.append(".")
            print(" ".join(row_cells))
        print("\n#: tall grass, P: you\n")
        print(f"Pikachu HP: {player.team.hp}/{player.team.max_hp} | Potions: {player.potions}")


def encounter_pokemon() -> Pokemon:
    wild_candidates = [
        Pokemon("Bulbasaur", max_hp=20, attack=7, defense=3, hp=20),
        Pokemon("Charmander", max_hp=18, attack=9, defense=2, hp=18),
        Pokemon("Squirtle", max_hp=22, attack=6, defense=4, hp=22),
        Pokemon("Pidgey", max_hp=15, attack=5, defense=1, hp=15),
        Pokemon("Rattata", max_hp=17, attack=6, defense=2, hp=17),
    ]
    chosen = random.choice(wild_candidates)
    chosen.heal_full()
    return chosen


def player_turn(player: Player, opponent: Pokemon) -> bool:
    while True:
        print("\nYour turn! Choose an action:")
        print("1) Thundershock (light attack)")
        print("2) Volt Tackle (heavy attack)")
        print("3) Use Potion")
        choice = input("> ").strip()
        if choice == "1":
            base = player.team.attack + random.randint(0, 4)
            damage = opponent.take_damage(base)
            print(f"Pikachu used Thundershock! It dealt {damage} damage.")
            return True
        if choice == "2":
            base = player.team.attack + 4 + random.randint(0, 5)
            damage = opponent.take_damage(base)
            recoil = max(1, damage // 4)
            player.team.take_damage(recoil)
            print(
                f"Pikachu used Volt Tackle! It dealt {damage} damage but took {recoil} recoil."
            )
            return True
        if choice == "3":
            if player.potions > 0:
                heal_amount = min(player.team.max_hp - player.team.hp, 12)
                player.team.hp += heal_amount
                player.potions -= 1
                print(f"Used a potion! Restored {heal_amount} HP. ({player.potions} left)")
            else:
                print("No potions left!")
            return True
        print("Invalid choice, try again.")


def wild_turn(player: Player, opponent: Pokemon) -> None:
    base = opponent.attack + random.randint(0, 3)
    damage = player.team.take_damage(base)
    print(f"{opponent.name} attacked! Pikachu took {damage} damage.")


def battle(player: Player) -> None:
    wild = encounter_pokemon()
    print(f"\nA wild {wild.name} appears!\n")
    while True:
        print(f"Pikachu HP: {player.team.hp}/{player.team.max_hp} | {wild.name} HP: {wild.hp}/{wild.max_hp}")
        player_turn(player, wild)
        if wild.is_fainted():
            print(f"\nYou won! {wild.name} fainted.\n")
            player.team.heal_full()
            return
        wild_turn(player, wild)
        if player.team.is_fainted():
            print("\nPikachu fainted! Rushing back to the Pokemon Center...\n")
            player.team.heal_full()
            return


def maybe_encounter(tile: tuple, grass_tiles: set) -> bool:
    if tile in grass_tiles:
        return random.random() < 0.35
    return False


def main() -> None:
    random.seed()
    world = World()
    player = Player(world.size)

    while True:
        world.display(player)
        direction = input("Move (w/a/s/d) or q to quit: ").strip().lower()
        if direction == "q":
            print("Thanks for playing!")
            return
        if direction not in {"w", "a", "s", "d"}:
            continue
        player.move(direction)
        if maybe_encounter((player.row, player.col), world.grass_tiles):
            battle(player)
            input("Press Enter to continue your adventure...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nGame interrupted. Goodbye!")
