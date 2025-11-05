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

    user_id = data[0]['user']['id']
    for rep in data:
        course_ids.append(rep['course_id'])
    
    return user_id, course_ids

def get_courses(course_ids):
    courses = []
    for course_id in course_ids:
        course = f"/courses/{course_id}"
        response = requests.get(baseurl + course, headers=headers)
        data = response.json()

        courses.append([course_id, data['name']])

    return courses

def get_assignment_per_course(user_id, course_ids):
    course_id, course_name = course_ids[-3]
    assignments = f"/users/{user_id}/courses/{course_id}/assignments"

    response = requests.get(baseurl + assignments, headers=headers)
    data = response.json()

    print(f"Assignments for {course_name}: \n")
    for rep in data:
        print(rep['name'])


user_id, course_ids = get_course_ids()
courses = get_courses(course_ids)
print(courses)
assignments = get_assignment_per_course(user_id, courses)


    

