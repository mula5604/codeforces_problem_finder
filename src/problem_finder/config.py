from pathlib import Path

HANDLE_FILE = Path.home() / ".codeforces_problem_finder_config.txt" # the path and file everything will be saved to

def save_handle(handle,handle_file=HANDLE_FILE):
    """ Saves the provided handle inside the home folder as .codeforces_problem_finder_config.txt.
    Args:
    handle: codeforces username.
    """

    handle_file.write_text(handle)

def read_handle(handle_file=HANDLE_FILE):
    """ Reads the handle from the file.
    Return:
    should return Handle. Returns None if no handle has been saved.
    """
    try:
        handle = handle_file.read_text()
        return handle.strip()
    except FileNotFoundError:
        return None

def setup_handle():
    """Asks the user to input their codeforces handle.
    """
    handle = str(input("ENTER YOUR CODEFORCES HANDLE: ")).strip()
    if handle == "":
        print("handle cannot be empty. Run setup again.")
    else:
        save_handle(handle)
        print("Saved.")
