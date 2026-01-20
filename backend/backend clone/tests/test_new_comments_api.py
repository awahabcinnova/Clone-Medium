"""
Test script for the new unified Comments API
"""
import requests
import json
import time
from typing import Dict, Any

BASE_URL = "http://localhost:8000/api/v1"

# Test user credentials with timestamp for uniqueness
TIMESTAMP = int(time.time())
TEST_USER_EMAIL = f"testuser{TIMESTAMP}@example.com"
TEST_USER_PASSWORD = "password123"
TEST_USERNAME = f"testuser{TIMESTAMP}"

# Global variables to store IDs from previous requests
user_token = None
user_id = None
post_id = None
comment_id = None


def print_response(title: str, response: requests.Response, data: Any = None):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    if data:
        print(f"Request Data: {json.dumps(data, indent=2)}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")


def register_test_user() -> bool:
    """Register a test user"""
    global user_id

    data = {
        "username": TEST_USERNAME,
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD,
        "full_name": "Test User"
    }

    response = requests.post(f"{BASE_URL}/auth/register", json=data)
    print_response("1. REGISTER USER", response, data)

    if response.status_code in [201, 200]:
        result = response.json()
        user_id = result.get("id")
        return True
    return False


def login_user() -> bool:
    """Login user and get token"""
    global user_token

    data = {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=data)
    print_response("2. LOGIN USER", response, data)

    if response.status_code == 200:
        result = response.json()
        user_token = result.get("access_token")
        return True
    return False


def create_test_post() -> bool:
    """Create a test post"""
    global post_id

    headers = {"Authorization": f"Bearer {user_token}"}
    data = {
        "title": "Test Post for Comments",
        "content": "This is a test post to add comments and replies",
        "description": "Testing comments API"
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data,
        headers=headers
    )
    print_response("3. CREATE POST", response, data)

    if response.status_code == 201:
        result = response.json()
        post_id = result.get("id")
        return True
    return False


def create_comments_and_replies() -> bool:
    """Create multiple comments with replies"""

    headers = {"Authorization": f"Bearer {user_token}"}

    # Create first comment
    data1 = {
        "content": "First comment on the post",
        "post_id": post_id,
        "parent_id": None
    }

    response1 = requests.post(
        f"{BASE_URL}/comments", json=data1, headers=headers)
    print_response("4. CREATE FIRST COMMENT", response1, data1)

    if response1.status_code != 201:
        return False

    comment_id_1 = response1.json().get("id")

    # Create replies to first comment
    data2 = {
        "content": "Reply to first comment",
        "post_id": post_id,
        "parent_id": comment_id_1
    }

    response2 = requests.post(
        f"{BASE_URL}/comments", json=data2, headers=headers)
    print_response("5. CREATE REPLY TO FIRST COMMENT", response2, data2)

    if response2.status_code != 201:
        return False

    data3 = {
        "content": "Another reply to first comment",
        "post_id": post_id,
        "parent_id": comment_id_1
    }

    response3 = requests.post(
        f"{BASE_URL}/comments", json=data3, headers=headers)
    print_response("6. CREATE SECOND REPLY TO FIRST COMMENT", response3, data3)

    if response3.status_code != 201:
        return False

    # Create second comment
    data4 = {
        "content": "Second comment on the post",
        "post_id": post_id,
        "parent_id": None
    }

    response4 = requests.post(
        f"{BASE_URL}/comments", json=data4, headers=headers)
    print_response("7. CREATE SECOND COMMENT", response4, data4)

    if response4.status_code != 201:
        return False

    comment_id_2 = response4.json().get("id")

    # Create reply to second comment
    data5 = {
        "content": "Reply to second comment",
        "post_id": post_id,
        "parent_id": comment_id_2
    }

    response5 = requests.post(
        f"{BASE_URL}/comments", json=data5, headers=headers)
    print_response("8. CREATE REPLY TO SECOND COMMENT", response5, data5)

    return response5.status_code == 201


def get_all_post_comments_with_replies() -> bool:
    """Get all comments and replies for the post"""

    response = requests.get(f"{BASE_URL}/comments/post/{post_id}/all")
    print_response("9. GET ALL COMMENTS WITH REPLIES", response)

    if response.status_code == 200:
        data = response.json()
        print(f"\n✓ Total Comments: {data.get('total_comments')}")
        print(f"✓ Comments Structure:")
        for comment in data.get('comments', []):
            print(f"  - Comment ID {comment['id']}: {comment['content']}")
            print(f"    Replies: {len(comment.get('replies', []))}")
            for reply in comment.get('replies', []):
                print(f"    - Reply ID {reply['id']}: {reply['content']}")

    return response.status_code == 200


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("NEW UNIFIED COMMENTS API TEST")
    print("="*60)

    steps = [
        ("Register User", register_test_user),
        ("Login User", login_user),
        ("Create Post", create_test_post),
        ("Create Comments & Replies", create_comments_and_replies),
        ("Get All Comments With Replies", get_all_post_comments_with_replies),
    ]

    passed = 0
    failed = 0

    for step_name, step_func in steps:
        try:
            if step_func():
                passed += 1
                print(f"✓ {step_name} - PASSED")
            else:
                failed += 1
                print(f"✗ {step_name} - FAILED")
        except Exception as e:
            failed += 1
            print(f"✗ {step_name} - ERROR: {str(e)}")

    print("\n" + "="*60)
    print(f"TEST SUMMARY: {passed} Passed, {failed} Failed")
    print("="*60)


if __name__ == "__main__":
    main()
