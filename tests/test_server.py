import pytest

import server


@pytest.fixture
def reset_data():
    # Sauvegarder les données initiales
    original_clubs = [club.copy() for club in server.clubs]
    original_competitions = [competition.copy() for competition in server.competitions]

    yield

    # Restaurer les données initiales
    server.clubs[:] = original_clubs
    server.competitions[:] = original_competitions


# Test book route - sad path
def test_book_unknown_club_displays_error_message(reset_data):
    # Arrange
    client = server.app.test_client()

    # Act
    response = client.get('/book/Fall Classic/Unknown Club')

    # Assert
    assert response.status_code == 200
    assert b'Something went wrong-please try again' in response.data
    assert b'Booking' not in response.data  # Ensure that the booking page is not displayed for unknown clubs


# Test book route - sad path
def test_book_past_competition_displays_error_message(reset_data):
    # Arrange
    client = server.app.test_client()
    past_competition = next(
        competition for competition in server.competitions if competition['name'] == 'Spring Festival'
    )
    past_competition['date'] = '2022-03-27 10:00:00'  # Set a past date for the competition

    # Act
    response = client.get('/book/Spring Festival/Iron Temple')

    # Assert
    assert response.status_code == 200
    assert b'You cannot book places for past competitions.' in response.data
    assert b'Booking' not in response.data  # Ensure that the booking page is not displayed for past competitions


# Test book route - sad path
def test_book_unknown_competition_displays_error_message(reset_data):
    # Arrange
    client = server.app.test_client()

    # Act
    response = client.get('/book/Unknown Competition/Iron Temple')

    # Assert
    assert response.status_code == 200
    assert b'Something went wrong-please try again' in response.data
    assert b'Booking' not in response.data  # Ensure that the booking page is not displayed for unknown competitions


# Test book route - happy path
def test_book_future_competition_displays_booking_page(reset_data):
    # Arrange
    client = server.app.test_client()
    future_competition = next(
        competition for competition in server.competitions if competition['name'] == 'Fall Classic'
    )

    future_competition['date'] = '2030-10-22 13:30:00'

    # Act
    response = client.get('/book/Fall Classic/Iron Temple')

    # Assert
    assert response.status_code == 200
    assert b'Booking' in response.data


# Test purchasePlaces route - happy path
def test_purchase_place_with_sufficient_points(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '4'
    fall_classic['numberOfPlaces'] = '13'

    assert iron_temple['points'] == '4'
    assert fall_classic['numberOfPlaces'] == '13'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 4},
    )

    # Assert
    assert response.status_code == 200
    assert b'Great-booking complete!' in response.data
    assert iron_temple['points'] == '0'
    assert fall_classic['numberOfPlaces'] == 9


# Test purchasePlaces route - sad path
def test_purchase_place_with_insufficient_points(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '4'
    fall_classic['numberOfPlaces'] = '13'

    assert iron_temple['points'] == '4'
    assert fall_classic['numberOfPlaces'] == '13'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 5},
    )

    # Assert
    assert response.status_code == 200
    assert b'You do not have enough points to book this number of places.' in response.data
    assert iron_temple['points'] == '4'
    assert fall_classic['numberOfPlaces'] == '13'


# Test purchasePlaces route - sad path
def test_purchase_place_with_insufficient_competition_places(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '20'
    fall_classic['numberOfPlaces'] = '4'

    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '4'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 5},
    )

    # Assert
    assert response.status_code == 200
    assert b'Sorry, we do not have enough places available for this competition.' in response.data
    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '4'


# Test purchasePlaces route - sad path
def test_purchase_place_with_more_than_12_places(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '20'
    fall_classic['numberOfPlaces'] = '20'

    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 13},
    )

    # Assert
    assert response.status_code == 200
    assert b'You cannot book more than 12 places.' in response.data
    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'


# Test purchasePlaces route - happy path
def test_purchase_place_with_exactly_12_places(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '20'
    fall_classic['numberOfPlaces'] = '20'

    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 12},
    )

    # Assert
    assert response.status_code == 200
    assert b'Great-booking complete!' in response.data
    assert iron_temple['points'] == '8'
    assert fall_classic['numberOfPlaces'] == 8


# Test purchasePlaces route - sad path
def test_purchase_place_with_zero_places(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '20'
    fall_classic['numberOfPlaces'] = '20'

    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': 0},
    )

    # Assert
    assert response.status_code == 200
    assert b'You cannot book less than 1 place.' in response.data
    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'


def test_purchase_place_with_negative_places(reset_data):
    # Arrange
    client = server.app.test_client()
    iron_temple = next(club for club in server.clubs if club['name'] == 'Iron Temple')
    fall_classic = next(competition for competition in server.competitions if competition['name'] == 'Fall Classic')

    iron_temple['points'] = '20'
    fall_classic['numberOfPlaces'] = '20'

    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'

    # Act
    response = client.post(
        '/purchasePlaces',
        data={'competition': 'Fall Classic', 'club': 'Iron Temple', 'places': -1},
    )

    # Assert
    assert response.status_code == 200
    assert b'You cannot book less than 1 place.' in response.data
    assert iron_temple['points'] == '20'
    assert fall_classic['numberOfPlaces'] == '20'


# Test showSummary route - sad path
def test_show_summary_with_unknown_email_returns_error_message():
    # Arrange
    client = server.app.test_client()

    # Act
    response = client.post(
        '/showSummary',
        follow_redirects=True,  # Suivre redirections pour obtenir la réponse finale
        data={'email': 'unknown@example.com'},
    )

    # Assert
    assert response.status_code == 200
    assert b'Sorry, that email wasn&#39;t found.' in response.data


# Test showSummary route - happy path
def test_show_summary_with_known_email_returns_welcome_page():
    # Arrange
    client = server.app.test_client()
    known_email = 'john@simplylift.co'

    # Act
    response = client.post('/showSummary', data={'email': known_email})

    # Assert
    assert response.status_code == 200
    assert b'john@simplylift.co' in response.data
