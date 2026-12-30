from hub import port, button, light_matrix
import motor
import color
import color_sensor
import distance_sensor
import force_sensor
import runloop

# Top speed of each motor in degrees per second.
# Medium motor = 1110, Large motor = 1050, Small motor = 660
MAX_A = 1110
MAX_D = 1110
MAX_F = 1110

LOW = 177
HIGH = 227

players = 1


def speed(percent, max_speed):
    return int(max_speed * percent / 100)


def turn_speed():
    return speed(90 / players, MAX_F)


def card_distance():
    mm = distance_sensor.distance(port.B)
    if mm == -1:        # -1 means nothing detected
        return 999
    return mm / 10        # convert to cm


def card_close():
    return card_distance() < 5


def card_clear():
    return card_distance() > 4


def is_black():
    return color_sensor.color(port.E) == color.BLACK


def not_black():
    return not is_black()


async def move_d(position):
    await motor.run_to_absolute_position(
        port.D, position, speed(7, MAX_D), direction=motor.SHORTEST_PATH)


async def home_f():
    await motor.run_to_absolute_position(
        port.F, 0, turn_speed(), direction=motor.SHORTEST_PATH)


async def deal_card(push_degrees):
    # Feed until the sensor sees a card
    while not card_close():
        await motor.run_for_degrees(port.A, -108, speed(100, MAX_A))
        await runloop.sleep_ms(10)

    await runloop.until(card_clear)
    await motor.run_for_degrees(port.A, push_degrees, speed(100, MAX_A))
    await runloop.sleep_ms(500)

    if is_black():
        # This was "broadcast message1 and wait"
        await move_d(HIGH)
        await home_f()

        await runloop.until(not_black)
        await runloop.sleep_ms(2000)
        await move_d(LOW)


async def auto_deal():
    await runloop.sleep_ms(5000)# time to choose the number of players
    await home_f()
    await move_d(LOW)

    rotation = int(360 / players)

    for round_number in range(9):
        for player in range(players):
            await motor.run_for_degrees(port.F, rotation, turn_speed())
            await runloop.sleep_ms(300)
            await deal_card(180)# 0.5 rotations


async def manual_deal():
    while True:
        if force_sensor.pressed(port.C):
            await move_d(LOW)
            await deal_card(144)# 0.4 rotations
        await runloop.sleep_ms(20)


async def choose_players():
    global players
    await light_matrix.write(str(players))

    while True:
        change = 0
        if button.pressed(button.RIGHT):
            change = 1
        elif button.pressed(button.LEFT):
            change = -1

        if change:
            players = max(1, players + change)
            await light_matrix.write(str(players))
            # wait for release so one press = one step
            while button.pressed(button.RIGHT) or button.pressed(button.LEFT):
                await runloop.sleep_ms(20)

        await runloop.sleep_ms(20)


runloop.run(choose_players(), auto_deal(), manual_deal())
