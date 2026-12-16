import json
from pathlib import Path
from playwright.sync_api import Playwright


# -------------------------------------------------------------------
# Test: Create Booking (POST request with static body)
# Request Type: POST
# Data :json file inside the test
# -------------------------------------------------------------------

def test_create_booking(playwright:Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    request_context = playwright.request.new_context()

    # #load data from JSON file   
    # file = open("tests/apitesting/post_request_body.json", "r")
    # request_body = json.load(file)

    json_file = Path(__file__).parent / "post_request_body.json"

    with open(json_file, "r", encoding="utf-8") as file:
            request_body = json.load(file)

        # Send POST request
    response = request_context.post(
            f"{base_url}/booking",
            data=request_body
        )

    #    # Send POST request
    # response = request_context.post(f"{base_url}/booking", data=request_body)

    # Extract response body
    response_body = response.json()
    print(response_body)

    # ------------------------------
    # Validations
    # ------------------------------
    assert response.ok
    assert response.status == 200

    # Validate top-level keys
    assert "bookingid" in response_body
    assert "booking" in response_body

    booking = response_body["booking"]

    # Validate booking details
    assert booking["firstname"] == "James"
    assert booking["lastname"] == "Brown"
    assert booking["totalprice"] == 111
    assert booking["depositpaid"] is True
    assert booking["additionalneeds"] == "Breakfast"

    # Validate booking dates (nested JSON object)
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"

    # Close the API context
    request_context.dispose()
