from flask import Flask, render_template, request, redirect, url_for, session
from dotenv import load_dotenv
import os
import random
import json

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
updateGiven=[]

def initializer():
    # Returns the initial list of players
    players = ["Sean", "Patrick", "Thomas", "Mark", "Sinead"]
    return players

global full_team
# Initialize the global team list
full_team = initializer()

@app.route('/restart',methods=['POST', 'GET'])
def restart():
    # Resets the team list and game state
    global full_team
    full_team = initializer()
    name = None
    game = 'true'
    return render_template("index.html", name=name, players=full_team, game=game)

@app.route('/',methods=['POST', 'GET'])
def home():
    # Main route for the game
    global full_team

    if not full_team:  # Reset if empty
        full_team = initializer()
    game = 'true'
    name = None

    if request.method == "POST":
        if len(full_team)>1:
            name = random.choice(full_team)
            full_team.remove(name)
        else:
            name = full_team[0]
            full_team.remove(name)

        if len(full_team)==0:
            game="false"

        updateGiven.append(name)

    return render_template("index.html", name = name, players = full_team, game = game)

if __name__ == "__main__":
    app.run(debug=True)



