# This is a API_Endpoint: https://6ac8f4fafd7c536b1bda3c01.mockapi.io/album/Graduation

from sys import exception

import requests

# 1. Get all the songs in the Graduation Album

API_ENDPOINT = "https://6ac8f4fafd7c536b1bda3c01.mockapi.io/album/Graduation"

try:
    getAllSongs = requests.get(API_ENDPOINT)
    getAllSongs.raise_for_status()
    print("Status Code", getAllSongs.status_code)
    responseofAllSongs = getAllSongs.json()
    print("Graduation Songs: ", responseofAllSongs)

    print("\n")
    print("*********Print 1 song *****************")

    # "https://6ac8f4fafd7c536b1bda3c01.mockapi.io/album/Graduation/1"

    getonesong = requests.get(API_ENDPOINT + "/1")
    print("Status Code", getonesong.status_code)
    responseofOneSong = getonesong.json()["name"]
    getRating = getonesong.json()["rate"]
    print("Get One Song: ", responseofOneSong)
    print("\n")
    print("Get rating: ", getRating)

except requests.exceptions.HTTPError as httperror:
    print("HTTP GET ERROR: ", httperror)

# 2. Post method

print("\n")
print("*********Creating a NEW SONG *****************")

try:
    goodLifesong = {
        
        "id": "4",
        "name": "good Life",
        "rate": 8,
    }

    responseofnewsong = requests.post(API_ENDPOINT, json=goodLifesong)
    print("Status Code", responseofnewsong.status_code)
    responseofnewsong.raise_for_status()
    print("NewSong Response: ", responseofnewsong.json())
except requests.exceptions.HTTPError as httperror:
    print("HTTP POST ERROR: ", httperror)

# PUT method

print("\n")
print("*********REPLACING a SONG *****************")

try:
    goodNightSong = {
        "id": "2",
        "name": "Good Night",
        "rate": "7"
    }

    responseofReplacement = requests.put(API_ENDPOINT + "/2", json=goodNightSong)
    print("Status Code", responseofReplacement.status_code)
    responseofReplacement.raise_for_status()
    print("Replacement Response song: ", responseofReplacement.json())
except requests.exceptions.HTTPError as httperror:
    print("HTTP PUT ERROR: ", httperror)

# DELETE method
print("\n")
print("*********DELETING a SONG *****************")

deleteIwonder = requests

try:
    deleteIwonder = requests.delete(API_ENDPOINT + "/3")
    print("Status Code", deleteIwonder.status_code)
    deleteIwonder.raise_for_status()
    print("Deleted Song: ", deleteIwonder.json())
except requests.exceptions.HTTPError as httperror:
    print("HTTP DELETE ERROR: ", httperror)
