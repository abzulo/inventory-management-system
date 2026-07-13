from unittest.mock import patch, Mock

import cli


def test_view_inventory():

    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = [
        {
            "id": 1,
            "product_name": "Organic Almond Milk",
            "brand": "Silk",
            "price": 6.99,
            "stock": 10
        }
    ]


    with patch("requests.get", return_value=mock_response):

        cli.view_inventory()



def test_add_product():

    mock_response = Mock()

    mock_response.status_code = 201


    user_inputs = [
        "123456789",
        "Test Milk",
        "Test Brand",
        "5.99",
        "20",
        "Water, Milk"
    ]


    with patch("builtins.input", side_effect=user_inputs):

        with patch(
            "requests.post",
            return_value=mock_response
        ):

            cli.add_product()



def test_update_stock():

    mock_response = Mock()

    mock_response.status_code = 200


    user_inputs = [
        "1",
        "50"
    ]


    with patch(
        "builtins.input",
        side_effect=user_inputs
    ):

        with patch(
            "requests.patch",
            return_value=mock_response
        ):

            cli.update_stock()



def test_delete_product():

    mock_response = Mock()

    mock_response.status_code = 200


    with patch(
        "builtins.input",
        return_value="1"
    ):

        with patch(
            "requests.delete",
            return_value=mock_response
        ):

            cli.delete_product()



def test_search_api():

    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "product_name": "Organic Almond Milk",
        "brand": "Silk"
    }


    with patch(
        "builtins.input",
        return_value="737628064502"
    ):

        with patch(
            "requests.get",
            return_value=mock_response
        ):

            cli.search_api()