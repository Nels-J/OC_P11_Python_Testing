import server


# Test showSummary route - sad path
def test_show_summary_with_unknown_email_returns_error_message():
    client = server.app.test_client()

    response = client.post(
        '/showSummary',
        follow_redirects=True,  # Suivre redirections pour obtenir la réponse finale
        data={'email': 'unknown@example.com'},
    )

    assert response.status_code == 200
    assert b'Sorry, that email wasn&#39;t found.' in response.data


# Test showSummary route - happy path
def test_show_summary_with_known_email_returns_welcome_page():
    client = server.app.test_client()

    # Utiliser un email connu pour le test
    known_email = 'john@simplylift.co'

    response = client.post('/showSummary', data={'email': known_email})

    assert response.status_code == 200
    assert b'john@simplylift.co' in response.data
