# Crescent Coyotes

Version 1.5.2 (shown at the bottom of the page and in the corner of the game screen).

A small pixel-art beat 'em up for the browser, in the style of old arcade brawlers. Four young fighters walk through the neighbourhood, from the shops at Townline to the schools on Nash Rd, the lake and Hwy 2 at night. Then they take on the parents.

**Play:** https://bilgehanerdem.github.io/Crescent-Coyotes-the-game/

## Fighters

| Fighter | Special |
|---|---|
| SharkBoy | GOAL SHOT! A ball that flies through every enemy in the lane |
| ProDuck | SUPER HERO LANDING! Super jump, then a slam that shakes the street |
| PinkLuna | I DON'T CARE! A yell that blows enemies back |
| Wade | TAKEDOWN! Dives forward and takes down everyone in front of him |

## Bosses

Enemy waves come between the bosses.

1. **Paul, Wade's dad.** Heals very slowly. Uses SNIKT! now and then: crosses his claws, then lunges with a double slash.
2. **Bill, Everest's dad.** Hard. Hits hard, attacks fast, takes less damage, and uses GIGA CHAD! (a flex that blows everyone near him away). Jump when he flexes: players in the air take half damage and stay on their feet.
3. **Zekiye, Everest's mom.** Unrealistically hard. Lots of health, takes about half damage, normal hits don't stop her, and she keeps using ULTRA GROUNDED!: everyone on screen gets hit and is stuck in place for 3 seconds. Mash buttons to break free sooner. A snack drops every so often during the fight.

## Power-ups

Every boss you beat gives the whole team a power-up. They stack, round after round, until the game ends.

- **Paul:** HP regen (+0.5 HP a second per power-up).
- **Bill:** +25 max HP for everyone.
- **Zekiye:** every hit 20% stronger.

Small badges under each health bar show them: R (regen), H (max HP), D (damage).

## Endless mode and leaderboard

After Zekiye the street starts over from Cherry Blossom Cres, and every round is a little harder: enemies and bosses get more health, hit harder, move faster and attack more often. Knocked-out players come back at the start of the next round. When everyone is down, type your name to put your score on the leaderboard. The leaderboard is saved in this browser.

## Controls

- **Keyboard (player 1):** WASD move, J punch, K kick, Space jump, L special.
- **Keyboard (player 2):** arrow keys move, . punch, / kick, Enter jump, Page Down special.
- **Controller (Xbox layout):** stick or D-pad · X punch · A jump · B kick · Y or RT special. PS5: Square punch, Cross jump, Circle kick, Triangle special.
- **Steam Controller:** with Steam running it plays as the arrow-keys player: X punch, A jump, LB or B kick, Y special.
- **Touch:** joystick and buttons under the game.
- **Co-op, up to 4:** on the fighter screen each player presses a button to join, picks a fighter and confirms. Press again to start. Fighters can't change during a game.
- **Pause:** P, Esc or Start, or the ⏸ Pause button at the top. **🏠 Main menu** goes back to the fighter screen.
- **🎮 Controls:** change any key or button; saved in your browser.

## Build

`src/template.html` is the game. `src/chars.json` is the animation table. Run `python3 src/build_index.py` to write `index.html`.

Most sprites are drawn in code with a small Pillow rig in `pixel-art/` (each folder has a `build.py`; Wade has `mk.py`, which writes his `build.py` from the base rig). Paul is drawn with the same rig (`pixel-art/paul/mk.py`), following a design made in Muse (`pixel-art/paul_muse/`). `src/test_game.js` is a Playwright test for the specials and the boss fights.

## Bug reports

Use **✉ Email a bug report** under the game. It opens an email to Bilgehan@kernelnorthlabs.com with the browser, fighters and any error messages filled in.
