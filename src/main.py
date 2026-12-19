import random
import requests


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


def filter_by_rating(problems, rating):
    """ Return the problems with the exact rating.
    Args:
    problems: list of problems.
    rating: the exact problem rating.

    Return:
    A list of problems.
    """
    matching_problems = [] # problems that passed all criteria
    for problem in problems:
        if "rating" not in problem:
            continue
        if problem["rating"] == rating:
            matching_problems.append(problem)

    return matching_problems


def remove_solved(problems, solved):
    """ Return the problems that are not solved.
    Args:
    problems: list of problems.
    solved: set of (contestId, index).

    Return:
    A list of problems.
    """
    unsolved_problems = []
    for problem in problems:
        key = (problem["contestId"], problem["index"])
        if key not in solved:
            unsolved_problems.append(problem)

    return unsolved_problems


def score_by_tags(problems, tags):
    """ Score each problem by how many tags it matches.
    Args:
    problems: list of problems.
    tags: Topics tag, ex(dp,math).

    Return:
    A list of problems sorted by score, highest first.
    """
    for problem in problems:
        problem["score"] = 0
        for tag in tags:
            if tag in problem["tags"]:
                problem["score"] += 1
    problems.sort(key=lambda problem: problem["score"], reverse=True)

    return problems


def keep_best(problems):
    """ Keep only the problems with the highest score.
    Args:
    problems: list of problems sorted by score, highest first.

    Return:
    A list of problems.
    """
    if len(problems) == 0:
        return []

    best_score = problems[0]["score"]
    best_problems = []
    for problem in problems:
        if problem["score"] == best_score:
            best_problems.append(problem)

    return best_problems

def make_link(problem):
    """ Return the codeforces link of a problem.
    Args:
    problem: a problem dict.

    Return:
    A link string.
    """
    return f"https://codeforces.com/problemset/problem/{problem['contestId']}/{problem['index']}"

def filter_by_contest_id(problems, min_contest_id):
    """ Return the problems from contests with an id at or above the given id, because contest ids increase over time.
    Args:
    problems: list of problems.
    min_contest_id: the lowest contest id to include. Higher ids are newer.

    Return:
    A list of problems.
    """
    # TODO: build this only if older problems become too easy
    raise NotImplementedError


def find_problem(*tags, rating=0, user=None):
    """ Return a random codeforces problem matching criteria.
    Args:
    rating: the exact problem rating.
    handle: codeforces username.
    tags: Topics tag, ex(dp,math).

    Return:
    A problem link or None if nothing matches.
    """
    problems = fetch_problems()
    if problems is None:
        return None

    matching_problems = filter_by_rating(problems, rating)

    if user:
        solved = fetch_solved(user)
        if solved is None:
            return None
        matching_problems = remove_solved(matching_problems, solved)

    if tags:
        matching_problems = score_by_tags(matching_problems, tags)
        matching_problems = keep_best(matching_problems)

    if len(matching_problems) > 0:
        return make_link(random.choice(matching_problems))
    else:
        print("No problem found matching criteria")
        return None


def main():
    handle = "MoneyMula"
    rating = int(input("ENTER PROBLEM RATINGS: "))
    raw = input("ENTER TAGS (comma separated) OR LEAVE EMPTY: ")

    tags = []
    for tag in raw.split(","):
        tag = tag.strip().lower()
        if tag != "":
            tags.append(tag)

    print(find_problem(*tags, rating=rating, user=handle))
    
main()


