import requests
import sys
username = input("Enter Github username: ")
url = f"https://api.github.com/users/{username}/repos"

params = {
    "per_page" : 100 ,
    "sort" : "updated"
}

try:
    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 404:
        print("GitHub user not found!")
        sys.exit()

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("GitHub is taking too long to respond. Please try again.")

except requests.exceptions.HTTPError as error:
    print("GitHub API error:", error)

except requests.exceptions.ConnectionError:
    print("Unable to connect to GitHub. Check your internet connection.")

except requests.exceptions.RequestException as error:
    print("An unexpected request error occurred:", error)

else:
    repos = response.json()

    if not repos:
        print("This user has no public repositories.")

    else:
        print(f"\nPublic repositories of {username}:")

        for repo in repos:
            repo_name = repo["name"]
            stars = repo["stargazers_count"]

            print(f"Repository: {repo_name} | Stars: {stars}")
