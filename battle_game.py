import random
from dataclasses import dataclass


@dataclass
class Move:
    name: str
    min_damage: int
    max_damage: int
    accuracy: float
    description: str

    def roll_damage(self) -> int:
        return random.randint(self.min_damage, self.max_damage)


class Fighter:
    def __init__(self, name: str, max_hp: int, moves: list[Move]):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.moves = moves

    @property
    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, amount: int) -> None:
        self.hp = max(0, self.hp - amount)

    def heal(self, amount: int) -> None:
        self.hp = min(self.max_hp, self.hp + amount)


class Battle:
    def __init__(self, player: Fighter, partner: Fighter, enemy: Fighter):
        self.player = player
        self.partner = partner
        self.enemy = enemy
        self.potions = 2

    def show_status(self) -> None:
        print("\n=== BATTLE STATUS ===")
        print(f"{self.player.name}: {self.player.hp}/{self.player.max_hp} HP")
        print(f"{self.partner.name}: {self.partner.hp}/{self.partner.max_hp} HP")
        print(f"Enemy {self.enemy.name}: {self.enemy.hp}/{self.enemy.max_hp} HP")
        print(f"Potions left: {self.potions}")
        print("=====================\n")

    def choose_move(self, fighter: Fighter) -> Move:
        print(f"Choose {fighter.name}'s move:")
        for i, move in enumerate(fighter.moves, start=1):
            print(
                f"  {i}. {move.name} "
                f"({move.min_damage}-{move.max_damage} dmg, "
                f"{int(move.accuracy*100)}% acc) - {move.description}"
            )

        while True:
            choice = input("Move number: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(fighter.moves):
                return fighter.moves[int(choice) - 1]
            print("Invalid move. Choose again.")

    def use_move(self, attacker: Fighter, target: Fighter, move: Move) -> None:
        print(f"{attacker.name} used {move.name}!")
        if random.random() > move.accuracy:
            print("But it missed!")
            return

        damage = move.roll_damage()
        target.take_damage(damage)
        print(f"It hit for {damage} damage!")
        if not target.is_alive:
            print(f"{target.name} has been knocked out!")

    def player_turn(self) -> None:
        acting = [f for f in (self.player, self.partner) if f.is_alive]

        for fighter in acting:
            if not self.enemy.is_alive:
                return

            print(f"\n-- {fighter.name}'s action --")
            print("1. Use move")
            if fighter is self.player:
                print("2. Use potion (+20 HP to player or partner)")

            while True:
                action = input("Action: ").strip()
                if action == "1":
                    move = self.choose_move(fighter)
                    self.use_move(fighter, self.enemy, move)
                    break
                if action == "2" and fighter is self.player:
                    self.try_potion()
                    break
                print("Invalid action.")

    def try_potion(self) -> None:
        if self.potions <= 0:
            print("No potions left. Turn wasted!")
            return

        print("Use potion on:")
        print(f"1. {self.player.name}")
        print(f"2. {self.partner.name}")
        target = None
        while target is None:
            choice = input("Target: ").strip()
            if choice == "1":
                target = self.player
            elif choice == "2":
                target = self.partner
            else:
                print("Choose 1 or 2.")

        self.potions -= 1
        before = target.hp
        target.heal(20)
        print(f"{target.name} healed from {before} to {target.hp} HP.")

    def enemy_turn(self) -> None:
        if not self.enemy.is_alive:
            return

        targets = [f for f in (self.player, self.partner) if f.is_alive]
        if not targets:
            return

        target = random.choice(targets)
        move = random.choice(self.enemy.moves)
        print(f"\n-- Enemy turn ({self.enemy.name}) --")
        self.use_move(self.enemy, target, move)

    def run(self) -> None:
        print("\nA rival appears with their monster!")
        print(f"You and {self.partner.name} will fight together!\n")

        round_number = 1
        while self.enemy.is_alive and (self.player.is_alive or self.partner.is_alive):
            print(f"\n===== ROUND {round_number} =====")
            self.show_status()
            self.player_turn()
            self.enemy_turn()
            round_number += 1

        self.show_status()
        if self.enemy.is_alive:
            print("You lost the battle... Train harder and try again!")
        else:
            print("Victory! You and your partner fought as one!")


def build_game() -> Battle:
    hero_moves = [
        Move("Blade Strike", 9, 15, 0.9, "A fast sword slash."),
        Move("Power Shot", 12, 18, 0.75, "Heavy ranged strike."),
        Move("Guard Break", 6, 11, 1.0, "Reliable attack that never misses."),
        Move("Focus Punch", 15, 22, 0.65, "Risky but huge damage."),
    ]

    partner_moves = [
        Move("Ember", 8, 13, 0.95, "A small burst of flame."),
        Move("Aqua Jet", 10, 16, 0.85, "A rushing water strike."),
        Move("Leaf Lash", 7, 14, 0.9, "Vine whip from below."),
        Move("Thunder Fang", 11, 19, 0.8, "Electrified bite attack."),
    ]

    enemy_moves = [
        Move("Shadow Claw", 7, 14, 0.9, "Dark slashing claws."),
        Move("Rock Burst", 9, 17, 0.8, "A blast of stone shards."),
        Move("Poison Mist", 6, 12, 0.95, "Corrosive toxic cloud."),
        Move("Dragon Pulse", 13, 20, 0.7, "High-power draconic beam."),
    ]

    player = Fighter("Player", 80, hero_moves)
    partner = Fighter("Voltiger", 90, partner_moves)
    enemy = Fighter("Nightmaw", 140, enemy_moves)

    return Battle(player, partner, enemy)


if __name__ == "__main__":
    random.seed()
    battle = build_game()
    battle.run()
