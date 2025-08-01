from model import Person
from utils import CouchDBConnector

import json
import requests
from typing import Any


class PersonRepository:
    def save(self, person: Person) -> Any:
        headers = CouchDBConnector.get_auth_header()
        url = CouchDBConnector.get_database_url()

        response = requests.post(
            url=url,
            headers=headers,
            data=json.dumps(person.to_dict())
        )

        if response.status_code == 201:
            print("Create with success!")
            return response.json()
        else:
            raise Exception(
                f"Error inserting: {response.status_code}, {response.text}")

    def find_by_id(self, id: str) -> Person | None:
        headers = CouchDBConnector.get_auth_header()
        url = CouchDBConnector.get_database_url() + "/" + id

        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            person_json = response.json()
            return Person.from_dict(person_json)
        elif response.status_code == 404:
            return None
        raise Exception(
            f"Error fetching: {response.status_code}, {response.text}")

    def update(self, person: Person) -> None:

        assert person._id is not None
        assert person._rev is not None

        headers = CouchDBConnector.get_auth_header()
        url = CouchDBConnector.get_database_url() + "/" + person._id

        person_dict = person.to_dict()
        response = requests.put(
            url=url,
            headers=headers,
            data=json.dumps(person_dict)
        )

        if response.status_code == 201:
            print("Updated successfully!")
        else:
            raise Exception(
                f"Error updating: {response.status_code}, {response.text}")

    def delete_by_id(self, person_id: str, person_rev: str) -> None:
        headers = CouchDBConnector.get_auth_header()
        url = (f"{CouchDBConnector.get_database_url()}"
               f"/{person_id}?rev={person_rev}")

        response = requests.delete(url, headers=headers)

        if response.status_code == 200:
            print("Deleted successfully!")
        else:
            raise Exception(
                f"Error deleting: {response.status_code}, {response.text}")
