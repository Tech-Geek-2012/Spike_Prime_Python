# LEGO Spike Prime Card Dealer

A card-dealing robot built with LEGO Spike Prime. Pick the number of players and it turns and deals cards to each one. It can also deal one card at a time when you press the force sensor.

I first coded it with blocks, then made this Python version with help from Claude (an AI).

## What you need

- LEGO Spike Prime hub
- 3 motors
- Distance sensor, color sensor and force sensor
- The SPIKE app (version 3)
- A deck of cards

## Ports

| Port | Part |
|---|---|
| A | Card feed motor |
| B | Distance sensor |
| C | Force sensor |
| D | Tilt motor |
| E | Color sensor |
| F | Rotating base motor |

## How to use it

1. Open a new Python project in the SPIKE app.
2. Delete the starter code and paste in `card_dealer.py`.
3. Load the cards and run the program.
4. In the first 5 seconds, use the left and right hub buttons to choose the number of players.
5. The robot deals up to 9 cards to each player.

Press the force sensor to deal a single card.

## Troubleshooting

- **Motor spins the wrong way:** it depends on how your robot is built. Flip the sign of that motor's degrees in the code.
- **Wrong speed:** set `MAX_A`, `MAX_D` and `MAX_F` to match your motors (small 660, medium 1110, large 1050).
- **Several cards come out, or none:** check that the deck is straight and the distance sensor can see the card.

## Known issues

It sometimes misfeeds, so it's still a work in progress.
