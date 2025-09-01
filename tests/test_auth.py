def test_register_success(client):
    response = client.post('/auth/register',json={
        'name' : 'Test User',
        'email' : 'testuser@gmail.com',
        'password' : 'testpassword',
        'role' : 'author'
    })

    assert response.status_code == 201 
    assert response.get_json()['message'] == 'User Registered successfully'


def test_register_existing_email(client):
    client.post('auth/register', json={
        'name':'user',
        'email':'user@gmail.com',
        'password':'userpassword',
        'role':'viewer'
    })

    response = client.post('auth/register', json={
        'name':'user',
        'email':'user@gmail.com',
        'password':'userpassword',
        'role':'viewer'
    })

    assert response.status_code == 422 , #"unprocessable entity"
    assert response.get_json()['message'] == 'Email already exists'


def test_login_success(client):
    client.post('auth/register', json={
        "name": "nick",
        "email": "nick@gmail.com",
        "password": "nickpassword",
        "role": "viewer"
    })

    response = client.post('auth/login', json={
        'email':'nick@gmail.com',
        'password':'nickpassword'
    })


    assert response.status_code == 200
    assert 'access_token' in response.json


def test_login_failure(client):
    response = client.post('auth/login', json={
        'email':'nonexistent@gmail.com',
        'password':'wrongpassword'
    })

    assert response.status_code == 401
    assert response.get_json()['message']=="Invalid email or password"