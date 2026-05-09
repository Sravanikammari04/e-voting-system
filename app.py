from flask import Flask, render_template, request, redirect
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

# Check if voter already voted
def has_voted(voter_id):
    try:
        with open("voted_users.txt", "r") as f:
            voters = f.read().splitlines()
            return str(voter_id) in voters
    except:
        return False

# Add voter to file
def add_voter(voter_id):
    with open("voted_users.txt", "a") as f:
        f.write(voter_id + "\n")


# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        voter_id = request.form['voter_id']
        name = request.form['name']

        if voter_id and name:
            if has_voted(voter_id):
                return """
                <html>
                <body style="display:flex;justify-content:center;align-items:center;height:100vh;
                background:linear-gradient(135deg,#ff9a9e,#fad0c4);font-family:Arial;">
                    <div style="background:white;padding:30px;border-radius:10px;text-align:center;">
                        <h2>❌ You already voted!</h2>
                    </div>
                </body>
                </html>
                """
            return redirect(f"/vote/{voter_id}")
        else:
            return "<h2>Invalid Input</h2>"

    return render_template('login.html')


# ---------------- VOTE ----------------
@app.route('/vote/<voter_id>', methods=['GET', 'POST'])
def vote(voter_id):

    # 🚫 Block if already voted (VERY IMPORTANT)
    if has_voted(voter_id):
        return "<h2 style='text-align:center;margin-top:200px;'>❌ You already voted!</h2>"

    if request.method == 'POST':
        candidate = request.form['candidate']

        # Extra safety check
        if has_voted(voter_id):
            return "<h2>You already voted!</h2>"

        blockchain.add_block(candidate)

        # Save voter id
        with open("voted_users.txt", "a") as f:
            f.write(str(voter_id) + "\n")

        return redirect('/result')

    return render_template('vote.html')


# ---------------- RESULT ----------------
@app.route('/result')
def result():
    votes = {
        "BJP": 0,
        "BRS": 0,
        "Janasena": 0,
        "Congress": 0
    }

    for block in blockchain.chain[1:]:
        if block.vote in votes:
            votes[block.vote] += 1

    return render_template('result.html', votes=votes)

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)