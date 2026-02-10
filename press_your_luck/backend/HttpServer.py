
import asyncio
import websockets
import sys
import subprocess
from flask import Flask, request
import flask
from game import SCREENS, SELECT
from dbHandler import set_game_board, update_state, get_game, add_game

app = Flask(__name__)

# Start a session to play
@app.route('/api/startPlay')
def startPlay():
    response = flask.jsonify( {"status" : 200, "gameId": add_game()})
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response 

# Get the score of a game
@app.route('/api/score/<game>')
def getScore(game):
    game_data = get_game(game) 
    response = flask.jsonify( {"score" : game_data[4]})
    response.headers.add('Access-Control-Allow-Origin', '*')

    return response

@app.route('/api/press/<game>')
def press(game):
    game_data = get_game(game) 
    if(game_data[3] != 0): # Game already ended :(
        response = flask.jsonify( {"status" : 403})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response

    # Add up the board information
    board_state = game_data[1] # Second item is the game state
    board_state = (board_state + 1) % len(SCREENS) # Increment the state
    index_state = game_data[2]
    index_state = (index_state + 1) % len(SELECT)

    # Update the board information
    set_game_board(game, board_state, index_state)
    update_state(game, 1) # Pause the game
    response = flask.jsonify( {"status" : 200})
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

#app.run(host='0.0.0.0')
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8001)