import asyncio
import websockets
from websockets.exceptions import ConnectionClosed, ConnectionClosedOK, ConnectionClosedError
import sys
import subprocess
import time
import os
import json
import logging

from random import randint
from game import SCREENS, SELECT
from dbHandler import set_game_board, update_state, get_game, set_money

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

'''
Initialization process
'''

async def handleIncomingMessage(websocket, path):
    game = path.replace("/websocket","").replace("/","")
    logger.info(f"WebSocket connection opened for game: {game}")

    try:
        async for message in websocket:
            try:
                data = json.loads(message)
                action = data['action']
                game_data = get_game(game)

                if not game_data:
                    logger.warning(f"Game not found: {game}")
                    await websocket.send(json.dumps({"state": "invalid", "error": "Game not found"}))
                    return

                # Begin a call for the first time
                if action == "start":
                    if game_data[3] != 0:  # Illegal 'start' call
                        await websocket.send(json.dumps({"state": "invalid", "error": "Game already started"}))
                        return
                    await wait_and_send(websocket, game)

                elif action == "continue":
                    # Confirm that this is ABLE to continue
                    if game_data[3] == 3:  # Illegal 'continue' call
                        await websocket.send(json.dumps({"state": "invalid", "error": "Game ended"}))
                        return

                    update_state(game, 0)  # Play again!
                    await wait_and_send(websocket, game)

            except json.JSONDecodeError as e:
                logger.error(f"Invalid JSON received for game {game}: {e}")
            except Exception as e:
                logger.error(f"Error processing message for game {game}: {e}")

    except ConnectionClosedOK:
        logger.info(f"Client disconnected normally for game: {game}")
    except ConnectionClosedError as e:
        logger.warning(f"Client disconnected with error for game {game}: {e}")
    except ConnectionClosed as e:
        logger.info(f"Connection closed for game {game}: {e}")
    except Exception as e:
        logger.error(f"Unexpected error in websocket handler for game {game}: {e}")
    finally:
        logger.info(f"WebSocket connection closed for game: {game}")


async def end_round(websocket, game):
    """Handle the end of a game round and send results to client."""
    try:
        game_data = get_game(game)
        board_state = game_data[1]  # Screen to use
        index_state = game_data[2]  # Index for the box to use
        box_loc = SELECT[index_state]

        screen_data = SCREENS[board_state]
        select_item = screen_data[box_loc]  # The SELECTION item

        if select_item[0] == 0:  # Whammy
            update_state(game, 3)  # End the game
            set_money(game, 0)
            await websocket.send(json.dumps({"screen": screen_data, "state": "whammy", "box": box_loc}))

        elif select_item[0] == 1:  # Reroll + money
            set_money(game, game_data[4] + select_item[1])
            if game_data[4] + select_item[1] >= (1000 * 4):
                flag = get_flag()
                await websocket.send(json.dumps({"screen": screen_data, "state": "reroll", "flag": flag, "box": box_loc}))
            else:
                await websocket.send(json.dumps({"screen": screen_data, "state": "reroll", "box": box_loc}))

        elif select_item[0] == 2:  # Vacation
            update_state(game, 3)  # End the game
            await websocket.send(json.dumps({"screen": screen_data, "state": "vacation", "location": select_item[1], "box": box_loc}))

        elif select_item[0] == 3:  # Money
            update_state(game, 3)  # End the game
            set_money(game, game_data[4] + select_item[1])
            await websocket.send(json.dumps({"screen": screen_data, "state": "amount", "location": select_item[1], "box": box_loc}))
        else:
            logger.error(f"Unknown select_item type: {select_item}")

    except ConnectionClosed:
        logger.info(f"Client disconnected during end_round for game: {game}")
        raise  # Re-raise to be caught by outer handler
    except Exception as e:
        logger.error(f"Error in end_round for game {game}: {e}")
        raise

async def wait_and_send(websocket, game):
    """Send game updates to the client in a loop until game ends or client disconnects."""
    counter = 0
    index = randint(0, len(SELECT))  # Current spot in the positioning
    board = randint(0, len(SCREENS))  # Current board to start with

    try:
        while counter < 500:
            game_data = get_game(game)

            # Check for heartbeat as well
            if game_data[3] != 0:  # current state - checking to see if it's NOT 0
                await end_round(websocket, game)
                return  # Exit condition for this...

            await asyncio.sleep(1)

            set_game_board(game, board, index)
            screen_data = json.dumps({
                "screen": SCREENS[board % len(SCREENS)],
                "state": None,
                "box": SELECT[index % len(SELECT)]
            })

            # Send back the board - this will raise ConnectionClosed if client disconnected
            await websocket.send(screen_data)

            index = (index + 1) % len(SELECT)
            board = (board + 1) % len(SCREENS)
            counter += 1

    except ConnectionClosed:
        logger.info(f"Client disconnected during wait_and_send loop for game: {game}")
        raise  # Re-raise to be caught by outer handler
    except Exception as e:
        logger.error(f"Error in wait_and_send for game {game}: {e}")
        raise 

def get_flag():
    with open('./flag.txt') as f:
            contents = f.read()
            return contents

async def main():
    """Start the WebSocket server."""
    logger.info("Starting WebSocket server on 0.0.0.0:8000")
    server = await websockets.serve(handleIncomingMessage, "0.0.0.0", 8000)
    logger.info("WebSocket server is ready and listening for connections")
    await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())