import random
import requests
from problem_finder import filter


def fetch_problems():
    """ Return all codeforces problems.
    Return:
    A list of problems or None if the request fails.
    """
    r=requests.get("https://codeforces.com/api/problemset.problems")
    data = r.json()
    if data["status"] != "OK":
        print("Request failed:", data["comment"])
        return None

    return data["result"]["problems"]


def fetch_solved(user):
    """ Return the problems a user has solved.
    Args:
    user: codeforces username.

    Return:
    A set of (contestId, index) or None if the request fails.
    """
    sub_r = requests.get("https://codeforces.com/api/user.status",params={"handle": user})
    sub_data = sub_r.json()
    if sub_data["status"] != "OK":
        print("Request failed:", sub_data["comment"])
        return None

    solved = set()
    for submission in sub_data["result"]:
        if submission["verdict"] == "OK":
            p = submission["problem"]
            solved.add((p["contestId"], p["index"]))

    return solved



def make_link(problem):
    """ Return the codeforces link of a problem.
    Args:
    problem: a problem dict.

    Return:
    A link string.
    """
    return f"https://codeforces.com/problemset/problem/{problem['contestId']}/{problem['index']}"



def find_problem(*tags, rating=0, user=None,newer=False):
    """ Return a random codeforces problem matching criteria.
    Args:
    rating: the exact problem rating.
    handle: codeforces username.
    tags: Topics tag, ex(dp,math).
    newer: if True, only include problems from early 2024 onwards.

    Return:
    A problem link or None if nothing matches.
    """
    problems = fetch_problems()
    if problems is None:
        return None

    matching_problems = filter.filter_by_rating(problems, rating)

    if user:
        solved = fetch_solved(user)
        if solved is None:
            return None
        matching_problems = filter.remove_solved(matching_problems, solved)

    if newer:
        matching_problems = filter.filter_by_contest_id(matching_problems)

    if tags:
        matching_problems = filter.score_by_tags(matching_problems, tags)
        matching_problems = filter.keep_best(matching_problems)

    if len(matching_problems) > 0:
        return random.choice(matching_problems)
    else:
        print("No problem found matching criteria")
        return None



