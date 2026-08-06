import json
import os
import requests

from config import CONFIG_FILE


def load_repositories():

    if not os.path.exists(CONFIG_FILE):

        with open(CONFIG_FILE, "w") as f:

            json.dump(
                {
                    "repositories": []
                },
                f,
                indent=4
            )


    with open(CONFIG_FILE, "r") as f:

        return json.load(f)["repositories"]



def save_repositories(repos):

    with open(CONFIG_FILE, "w") as f:

        json.dump(
            {
                "repositories": repos
            },
            f,
            indent=4
        )



def add_repository(url):

    if not url.startswith("http"):

        url = "https://" + url


    url = url.rstrip("/")


    repos = load_repositories()


    if url in repos:

        print(
            "Repository already exists:",
            url
        )

        return


    repos.append(url)

    save_repositories(repos)


    print(
        "Repository added:",
        url
    )



def find_module(module):

    repos = load_repositories()

    print("Repositories:")
    print(repos)

    for repo in repos:

        list_url = repo.rstrip("/") + "/list.txt"

        print("Opening:", list_url)

        try:

            response = requests.get(
                list_url,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                    "Accept": "text/plain,text/html,*/*"
                },
                timeout=10
            )

            print("Status:", response.status_code)
            print("Content:")
            print(repr(response.text))


            modules = [
                x.strip()
                for x in response.text.splitlines()
                if x.strip()
            ]

            print("Modules:", modules)


            if module in modules:

                print("FOUND:", module)

                return repo


        except Exception as e:

            print("ERROR:", e)


    return None