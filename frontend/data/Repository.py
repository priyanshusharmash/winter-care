import requests as req
from constants import BASE_URL
from components.Question import Question

def __get_location():
    response = req.get(
        "https://ipwho.is/",
        timeout=10
    )
    response.raise_for_status()

    data = response.json()

    if not data["success"]:
        raise Exception("Unable to detect location.")

    return data["latitude"], data["longitude"]


def get_temperature():
    latitude, longitude = __get_location()

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m",
        "timezone": "auto"
    }

    response = req.get(
        url,
        params=params,
        timeout=10
    )
    response.raise_for_status()

    return response.json()["current"]["temperature_2m"]



def get_survey() -> list[Question] | None:

    try:
        response= req.get(
            url=f'{BASE_URL}/generate-survey',
            timeout=30
        )

        if response.status_code == 429:
            raise Exception('Survey generation limit exceeded.')

        response.raise_for_status()
        data=response.json()
        questions_data = data['result']['questions']
        questions = []
        for index,question_data in enumerate(questions_data,start=1):
            question = Question(
                id = index,
                text=question_data['question'],
                options = question_data['options']
            )
            questions.append(question)
        return questions
    
    except req.exceptions.Timeout:
        raise Exception("The server took too long to respond.")

    except req.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

    except (ValueError, KeyError, TypeError):
        raise Exception("Invalid response received from the server.")

def get_analysis():

    try:
        response = req.get(
            url=f'{BASE_URL}/analyze-health',
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        return data['data']

    except req.exceptions.Timeout:
        raise Exception("The server took too long to respond.")

    except req.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

    except (ValueError, KeyError, TypeError):
        raise Exception("Invalid response received from the server.")


def submit_survey(
    questions: list[Question],
    temperature
) -> None:

    try:
        payload = {
            "questions": [
                {
                    "id": question.id,
                    "question": question.text,
                    "options": question.options,
                    "answer": question.answer
                }
                for question in questions
            ],
            "temperature": temperature
        }

        response = req.post(
            url=f'{BASE_URL}/analyze-health',
            json=payload,
            timeout=60
        )

        response.raise_for_status()

    except req.exceptions.Timeout:
        raise Exception("The server took too long to respond.")

    except req.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")