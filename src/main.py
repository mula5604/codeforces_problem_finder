from src import fetch


def main():
    handle = "MoneyMula" # change into your handle
    rating = int(input("ENTER PROBLEM RATINGS: "))
    raw = input("ENTER TAGS (COMMA SEPERATED) OR LEAVE EMPTY: ")

    tags = []
    for tag in raw.split(","):
        tag = tag.strip().lower()
        if tag != "":
            tags.append(tag)

    print(fetch.make_link(fetch.find_problem(*tags, rating=rating, user=handle)))
    
main()


