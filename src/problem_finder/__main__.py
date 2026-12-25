from problem_finder import fetch
from problem_finder import config


def main():
    read_handle = config.read_handle()
    if read_handle == None or read_handle == "":
        handle = input("ENTER YOUR CODEFORCES HANDLE: ").strip()
    else:
        handle = read_handle

    rating = int(input("ENTER A PROBLEM RATING: "))
    raw_tags = str(input("ENTER TAGS (COMMA SEPARATED) OR LEAVE EMPTY: "))
    questions_after_2024 = str(input("ONLY SHOW PROBLEMS FROM 2024 ONWARDS? (YES/NO): ")).strip().upper()

    newer = False
    if questions_after_2024 in ["YES","Y"]:
        newer = True

    tags = []
    for tag in raw_tags.split(","):
        tag = tag.strip().lower()
        if tag != "":
            tags.append(tag)

    problem = fetch.find_problem(*tags, rating=rating, user=handle, newer=newer)
    if problem is not None:
        print(fetch.make_link(problem))
    
if __name__ == "__main__":
    main()


