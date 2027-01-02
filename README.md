# Backgammon 3D

A complete 3D backgammon game in a single HTML file. It has a realistic board, physics-based dice, a computer opponent with three strength levels, and online play with a friend over WebRTC. It needs no install, no build step and no server.

![Felt board seen from above](screenshots/felt-board.png)

![Solid wood board with the camera tilted](screenshots/wood-board-tilted.png)

## Play

Open `index.html` in Chrome, Edge, Firefox or Safari. Everything is inside that one file: the game, the 3D library (three.js r128) and the fonts. It works offline.

If GitHub Pages is turned on for this repo (Settings → Pages → deploy from the `main` branch, root folder), the game is also playable at the Pages address, and online play works there.

## Features

- **Full rules.** Bar entry, hitting, bearing off, the forced larger die, doubles played four times, gammons and backgammons.
- **Match play.** Matches of 1–15 points or a money game, with a doubling cube (take or drop), the Crawford rule and the Jacoby rule.
- **Opponents.** The computer plays at Easy, Medium or Hard (Hard looks one roll ahead) and makes its own cube decisions. You can also play two people on one screen, or watch the computer play itself.
- **Online play.** Two players on different devices connect directly through WebRTC by swapping copy-paste invite and reply codes. Moves go straight between the browsers, with no game server.
- **Realistic 3D.**
  - Beveled wood frame with brass hinges.
  - Choice of felt or solid-wood playing surface with inlaid points.
  - Soft studio lighting and contact shadows.
- **Physics-based dice.** Each die is simulated as a rigid cube that tumbles, bounces off the walls, checkers and the other die, and comes to rest on the rolled number.
- **Play aids.**
  - Click-or-drag moves with highlighted legal targets.
  - Undo and confirm-turn.
  - Hints, auto-play of forced moves, pip counts and point numbers.
- **Settings.** Five colour themes (including Tavla wood), every colour adjustable, camera tilt from straight down to 40°, animation speed, dice style and sound.
- **Talk Tavla.** A switch in the header turns on Turkish coffeehouse table talk. The player sitting opposite you calls out each of their rolls by its traditional Turkish name (Şeş Beş!, Dü Şeş!, Dubara!) in a comic-book burst. They also tease you with classic kahvehane expressions in speech balloons when the moment fits: a hit, a closed door, a blockade, a lucky roll, a gammon on the way, and more. Recorded voice clips play together with their balloons: dice clips in `sounds/` (named by combination, like `6-5.mp3`) and expression clips in `sounds/expressions/` (numbered 1–11 as in the expressions list; `1-a.mp3`, `1-b.mp3` and so on are alternatives for condition 1, picked at random). Pre-game calls (`sounds/calls/before-*.mp3`) are picked at random as each game starts. Friendly teasing calls (`sounds/calls/during-*.mp3`) play when you wait more than 10 seconds after your dice land. When the opponent wins a single game (not a gammon), one of the `sounds/calls/afterwin-*.mp3` lines plays before the result. When the opponent wins a gammon or backgammon, one of the `sounds/calls/afterwinwithgammon-*.mp3` lines plays instead. If it is your turn and you haven't rolled for 10 seconds, a `sounds/calls/no-roll-long-time-*.mp3` line plays. If you rolled but haven't played for 10 seconds, a `sounds/calls/no-play-long-time-*.mp3` line plays, and again every 10 seconds while you keep waiting. If you are on the bar against a fully closed home board and your turn passes, a `sounds/calls/closed-*.mp3` line plays. When the opponent hits your checker, one of the hit recordings plays at random: the expression 1 clips or the `sounds/calls/hit-*.mp3` lines. When the opponent wins the whole match, a `sounds/calls/matchlost-*.mp3` line plays in place of the end-of-game line. When a dice name and an expression happen together, the dice name always comes first. After adding recordings, run `python3 tools/build-voices.py` to rebuild them into `index.html`.
- **Keyboard shortcuts.** R roll, D double, U undo, Enter done, Esc cancel.

## Online play

1. Player one presses **Online → Host a game**, picks a colour, presses **Create invite code** and sends the code to their friend.
2. Player two opens the game, goes to **Online → Join a game**, pastes the code, presses **Create reply code** and sends the reply back.
3. Player one pastes the reply and presses **Connect**.

With **Use a public STUN server** on, players on different networks can connect. Turn it off to play on the same Wi-Fi without contacting any server. Some strict office or mobile networks block direct connections.

Online play does not work inside the Claude artifact viewer, which blocks WebRTC. Use the downloaded file or the GitHub Pages address instead.

## Credits

- [three.js](https://threejs.org) r128, MIT License, bundled in `index.html`. Its network file loaders are disabled because the game draws everything itself.
- Fonts: Marcellus, Outfit and Bangers, SIL Open Font License, embedded in `index.html`.
- Icons in `icons/`, as PNG in several sizes and as SVG.
