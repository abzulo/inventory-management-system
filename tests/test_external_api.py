from unittest.mock import patch, Mock

from openfoodfacts import get_product


def test_get_product_success():

    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "ingredients_text": "Water, almonds"
        }
    }


    with patch("requests.get", return_value=mock_response):

        product = get_product("737628064502")


        assert product is not None
        assert product["barcode"] == "737628064502"
        assert product["product_name"] == "Organic Almond Milk"
        assert product["brand"] == "Silk"



def test_get_product_not_found():

    mock_response = Mock()

    mock_response.status_code = 200

    mock_response.json.return_value = {
        "status": 0
    }


    with patch("requests.get", return_value=mock_response):

        product = get_product("000000000000")


        assert product is None



def test_api_connection_error():

    with patch(
        "requests.get",
        side_effect=Exception("Connection failed")
    ):

        product = get_product("123456")

        assert product is None