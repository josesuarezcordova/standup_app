
def initializer():
    global team_list
    team_list = ["Theresa", "Joe", "Kapil", "George", "Jay", "Jose"]

    return team_list

@app.route('/',methods=['POST', 'GET'])
@app.route('/home',methods=['POST', 'GET'])
def home():
    global team_list
    initializer()
    game_var="true"
    print("start ",team_list)
    return render_template("meeting.html",game = game_var, players = team_list)

def displaytext():
    return "Hello from /home !"