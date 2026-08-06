import os
import sys


# ==================================
# CMI user folder
# ==================================

CMI_HOME = os.path.join(
    os.path.expanduser("~"),
    ".cmi"
)


os.makedirs(
    CMI_HOME,
    exist_ok=True
)


# ==================================
# Repository configuration
# ==================================

CONFIG_FILE = os.path.join(
    CMI_HOME,
    "repos.json"
)


# ==================================
# Clex runtime location
# ==================================

def get_clex_runtime():

    # Si CMI est lancé depuis un dossier Clex
    current = os.getcwd()

    runtime = os.path.join(
        current,
        "runtime"
    )


    if os.path.exists(runtime):

        return runtime


    # Sinon chercher dans le dossier utilisateur
    home_runtime = os.path.join(
        os.path.expanduser("~"),
        "Clex",
        "runtime"
    )


    if os.path.exists(home_runtime):

        return home_runtime


    # Dernier recours :
    # créer un dossier runtime local

    return runtime



CLEX_RUNTIME = get_clex_runtime()


# ==================================
# CMI information
# ==================================

CMI_NAME = "Clex Module Installer"

CMI_VERSION = "1.0"


# ==================================
# Temporary files
# ==================================

TEMP_FOLDER = os.path.join(
    CMI_HOME,
    "temp"
)


os.makedirs(
    TEMP_FOLDER,
    exist_ok=True
)