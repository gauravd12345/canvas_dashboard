import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

baseurl = "https://sjsu.instructure.com/api/v1"


def get_course_ids():
    course_ids = []

    enrollments = "/users/self/enrollments"
    response = requests.get(baseurl + enrollments, headers=headers)
    data = response.json()

    for rep in data:
        course_ids.append(rep['course_id'])

    return course_ids

def get_courses(course_ids):
    courses = []
    for course_id in course_ids:
        course = f"/courses/{course_id}"
        response = requests.get(baseurl + course, headers=headers)
        data = response.json()

        courses.append(data['name'])

    return courses


course_ids = get_course_ids()
courses = get_courses(course_ids)

print(courses)

    

