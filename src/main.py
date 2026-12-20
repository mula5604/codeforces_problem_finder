from fetch import *
from filter import *


def main():
    handle = "MoneyMula" # change into your handle
    rating = int(input("ENTER PROBLEM RATINGS: "))
    raw = input("ENTER TAGS (comma separated) OR LEAVE EMPTY: ")

    tags = []
    for tag in raw.split(","):
        tag = tag.strip().lower()
        if tag != "":
            tags.append(tag)

    print(find_problem(*tags, rating=rating, user=handle))
    
main()


