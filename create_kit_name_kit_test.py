import sender_stand_request


def get_new_user_token():
    response = sender_stand_request.post_new_user()
    assert response.status_code == 201
    return response.json()["authToken"]


def get_kit_body(name):
    return {"name": name}


def positive_assert(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )

    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )

    assert response.status_code == 400


# Prueba 1: nombre de un carácter
def test_create_kit_name_one_character():
    positive_assert(get_kit_body("a"))


# Prueba 2: nombre de 511 caracteres
def test_create_kit_name_511_characters():
    positive_assert(get_kit_body("A" * 511))


# Prueba 3: nombre vacío
def test_create_kit_name_empty():
    negative_assert_code_400(get_kit_body(""))


# Prueba 4: nombre de 512 caracteres
def test_create_kit_name_512_characters():
    negative_assert_code_400(get_kit_body("A" * 512))


# Prueba 5: caracteres especiales
def test_create_kit_name_special_characters():
    positive_assert(get_kit_body('№%@" ,'))


# Prueba 6: espacios
def test_create_kit_name_with_spaces():
    positive_assert(get_kit_body(" A Aaa "))


# Prueba 7: números como texto
def test_create_kit_name_numbers():
    positive_assert(get_kit_body("123"))


# Prueba 8: falta el parámetro name
def test_create_kit_without_name():
    negative_assert_code_400({})


# Prueba 9: name es un número
def test_create_kit_name_number_type():
    negative_assert_code_400({"name": 123})