# import requests

# username = input("Enter github usernames: ")

# usernames = username.split(",")

# with open("github_user.txt", "w") as file:

#     for user in usernames:

#         url = f"https://api.github.com/users/{user.strip()}"

#         response = requests.get(url)

#         if response.status_code == 200:

#             data = response.json()

#             print("Login:", data["login"])
#             print("Followers:", data["followers"])

#             file.write("Login: " + data["login"] + "\n")
#             file.write("Followers: " + str(data["followers"]) + "\n")
#             file.write("------------------\n")

#         else:
#             print("User not found:", user)


import requests

city = input("Enter city: ")
cities = city.split(",")


with open("weather.txt", "w") as file:
        for city in cities:
            url = f"https://wttr.in/{city}?format=j1"

            response = requests.get(url)
            data = response.json()



            file.write("City " + city + "\n")
            file.write("Temperature: " + data["current_condition"][0]["temp_C"] + "\n")
            file.write("Humidity: " + data["current_condition"][0]["humidity"] + "\n")
            file.write("Condition: " + data["current_condition"][0]["weatherDesc"][0]["value"] + "\n")
            file.write("--------------\n")