import json
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for


def load_clubs():
    with open('clubs.json') as c:
        list_of_clubs = json.load(c)['clubs']
        return list_of_clubs


def load_competitions():
    with open('competitions.json') as comps:
        list_of_competitions = json.load(comps)['competitions']
        return list_of_competitions


app = Flask(__name__)
app.secret_key = 'something_special'

competitions = load_competitions()
clubs = load_clubs()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/showSummary', methods=['POST'])
# QA: camelCase function name changed to snake_case for consistency with Python naming conventions
def show_summary():

    club = [club for club in clubs if club['email'] == request.form['email']]

    # QA: Added check for empty club list to handle unknown email case
    if not club:
        flash("Sorry, that email wasn't found.")
        return redirect(url_for('index'))

    return render_template('welcome.html', club=club[0], competitions=competitions)


@app.route('/book/<competition>/<club>')
def book(competition, club):
    found_club = next((c for c in clubs if c['name'] == club), None)
    found_competition = next((c for c in competitions if c['name'] == competition), None)

    if not found_competition or not found_club:
        flash('Something went wrong-please try again')
        return render_template('welcome.html', club=found_club, competitions=competitions)

    competition_date = datetime.strptime(found_competition['date'], '%Y-%m-%d %H:%M:%S')

    if competition_date < datetime.now():
        flash('You cannot book places for past competitions.')
        return render_template('welcome.html', club=found_club, competitions=competitions)

    return render_template('booking.html', club=found_club, competition=found_competition)


@app.route('/purchasePlaces', methods=['POST'])
def purchase_places():
    competition = [c for c in competitions if c['name'] == request.form['competition']][0]
    club = [c for c in clubs if c['name'] == request.form['club']][0]
    places_required = int(request.form['places'])

    if places_required <= 0:
        flash('You cannot book less than 1 place.')
        return render_template('welcome.html', club=club, competitions=competitions)

    if places_required > 12:
        flash('You cannot book more than 12 places.')
        return render_template('welcome.html', club=club, competitions=competitions)

    if places_required > int(club['points']):
        flash('You do not have enough points to book this number of places.')
        return render_template('welcome.html', club=club, competitions=competitions)

    if places_required > int(competition['numberOfPlaces']):
        flash('Sorry, we do not have enough places available for this competition.')
        return render_template('welcome.html', club=club, competitions=competitions)

    competition['numberOfPlaces'] = int(competition['numberOfPlaces']) - places_required
    club['points'] = str(int(club['points']) - places_required)
    flash('Great-booking complete!')

    return render_template('welcome.html', club=club, competitions=competitions)


# TODO: Add route for points display


@app.route('/logout')
def logout():
    return redirect(url_for('index'))
