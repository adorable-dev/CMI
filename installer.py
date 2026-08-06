import os
import subprocess
import requests


from config import CLEX_RUNTIME, TEMP_FOLDER
from repository import find_module



def download(url):

    response = requests.get(url)

    response.raise_for_status()

    return response.text



def install_module(name):


    repo = find_module(name)


    if repo is None:

        print(
            "Module not found:",
            name
        )

        return



    print(
        "Found module in:",
        repo
    )


    info_url = (
        repo.rstrip("/")
        + "/"
        + name
        + ".txt"
    )


    info = download(info_url)



    module_url = None
    requirements_url = None


    for line in info.splitlines():

        if line.startswith("module="):

            module_url = line.split(
                "=",
                1
            )[1]


        elif line.startswith("requirements="):

            requirements_url = line.split(
                "=",
                1
            )[1]



    if module_url is None:

        print(
            "Invalid module file"
        )

        return



    os.makedirs(
        CLEX_RUNTIME,
        exist_ok=True
    )



    # Télécharger le module

    code = download(
        module_url
    )


    path = os.path.join(
        CLEX_RUNTIME,
        name + ".py"
    )


    with open(
        path,
        "w",
        encoding="utf8"
    ) as f:

        f.write(code)



    print(
        "Installed:",
        path
    )



    # Installer requirements

    if requirements_url:


        req_file = (
            name
            +
            "-requirements.txt"
        )


        req_path = os.path.join(
            TEMP_FOLDER,
            req_file
        )


        req = download(
            requirements_url
        )


        with open(
            req_path,
            "w",
            encoding="utf8"
        ) as f:

            f.write(req)



        subprocess.run(
            [
                "pip",
                "install",
                "-r",
                req_path
            ]
        )