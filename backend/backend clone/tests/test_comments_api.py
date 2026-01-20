"""
Test script for Comments and Replies API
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
        user_id = result.get("user", {}).get("id")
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


def create_comment() -> bool:
    """Create a comment on the post"""
    global comment_id

    headers = {"Authorization": f"Bearer {user_token}"}
    data = {
        "content": "This is a test comment on the post",
        "post_id": post_id,
        "parent_id": None
    }

    response = requests.post(
        f"{BASE_URL}/comments",
        json=data,
        headers=headers
    )
    print_response("4. CREATE COMMENT", response, data)

    if response.status_code == 201:
        result = response.json()
        comment_id = result.get("id")
        return True
    return False


def create_reply_to_comment() -> bool:
    """Create a reply to the comment"""

    headers = {"Authorization": f"Bearer {user_token}"}
    data = {
        "content": "This is a reply to the comment",
        "post_id": post_id,
        "parent_id": comment_id
    }

    response = requests.post(
        f"{BASE_URL}/comments",
        json=data,
        headers=headers
    )
    print_response("5. CREATE REPLY TO COMMENT", response, data)

    return response.status_code == 201


def create_another_reply() -> bool:
    """Create another reply to the comment"""

    headers = {"Authorization": f"Bearer {user_token}"}
    data = {
        "content": "This is another reply to the comment",
        "post_id": post_id,
        "parent_id": comment_id
    }

    response = requests.post(
        f"{BASE_URL}/comments",
        json=data,
        headers=headers
    )
    print_response("6. CREATE ANOTHER REPLY", response, data)

    return response.status_code == 201


def get_post_comments() -> bool:
    """Get all comments for the post"""

    headers = {"Authorization": f"Bearer {user_token}"}
    response = requests.get(
        f"{BASE_URL}/comments/post/{post_id}",
        headers=headers
    )
    print_response("7. GET POST COMMENTS", response)

    return response.status_code == 200


def get_comment_replies() -> bool:
    """Get replies to the comment"""

    headers = {"Authorization": f"Bearer {user_token}"}
    response = requests.get(
        f"{BASE_URL}/comments/{comment_id}/replies",
        headers=headers
    )
    print_response("8. GET COMMENT REPLIES", response)

    return response.status_code == 200


def update_comment() -> bool:
    """Update the comment"""

    headers = {"Authorization": f"Bearer {user_token}"}
    data = {
        "content": "This is an updated test comment"
    }

    response = requests.put(
        f"{BASE_URL}/comments/{comment_id}",
        json=data,
        headers=headers
    )
    print_response("9. UPDATE COMMENT", response, data)

    return response.status_code == 200


def delete_comment_test() -> bool:
    """Delete the comment"""

    headers = {"Authorization": f"Bearer {user_token}"}
    response = requests.delete(
        f"{BASE_URL}/comments/{comment_id}",
        headers=headers
    )
    print_response("10. DELETE COMMENT", response)

    return response.status_code == 204


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("COMMENTS AND REPLIES API TEST")
    print("="*60)

    steps = [
        ("Register User", register_test_user),
        ("Login User", login_user),
        ("Create Post", create_test_post),
        ("Create Comment", create_comment),
        ("Create Reply 1", create_reply_to_comment),
        ("Create Reply 2", create_another_reply),
        ("Get Post Comments", get_post_comments),
        ("Get Comment Replies", get_comment_replies),
        ("Update Comment", update_comment),
        ("Delete Comment", delete_comment_test),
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
