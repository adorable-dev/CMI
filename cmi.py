import sys

from repository import add_repository
from installer import install_module



VERSION = "1.0"



def help():

    print("""
CMI - Clex Module Installer

Commands:

    cmi addrepo <url>
        Add a module repository


    cmi install <module>
        Install a Clex module


    cmi version
        Show version


Example:

    cmi addrepo https://example.com/clex
    cmi install physics

""")



def main():

    if len(sys.argv) < 2:

        help()

        return



    command = sys.argv[1]



    if command == "addrepo":

        if len(sys.argv) < 3:

            print(
                "Missing repository URL"
            )

            return


        add_repository(
            sys.argv[2]
        )



    elif command == "install":

        if len(sys.argv) < 3:

            print(
                "Missing module name"
            )

            return


        install_module(
            sys.argv[2]
        )



    elif command == "version":

        print(
            "CMI",
            VERSION
        )


    else:

        help()



if __name__ == "__main__":

    main()