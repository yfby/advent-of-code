import os

import requests
from dotenv import load_dotenv

emv_loaded = load_dotenv()

if not emv_loaded:
    raise RuntimeError("Failed to load .env file")

cookie = str(os.getenv("ADVENT_OF_CODE_COOKIE"))


class FailedFetch(Exception):
    """Failed to fetch data."""


def get_day1_input():
    url = "https://adventofcode.com/2026/day/1/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip().splitlines()


def get_day2_input():
    url = "https://adventofcode.com/2026/day/2/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text


def get_day3_input():
    url = "https://adventofcode.com/2026/day/3/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip().splitlines()


def get_day4_input():
    url = "https://adventofcode.com/2026/day/4/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip().splitlines()


def get_day5_input():
    url = "https://adventofcode.com/2026/day/5/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip()


def get_day6_input():
    url = "https://adventofcode.com/2026/day/6/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip().splitlines()


def get_day7_input():
    url = "https://adventofcode.com/2026/day/7/input"

    response = requests.get(
        url,
        cookies={"session": cookie},
        timeout=10,
    )

    if response.status_code != 200:
        raise FailedFetch(f"Failed to fetch input data: {response.status_code}")

    return response.text.strip().splitlines()
