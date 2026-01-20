"""
Test script to verify posts include author full_name
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

# Test user credentials
TIMESTAMP = int(time.time())
TEST_USER_EMAIL = f"testuser{TIMESTAMP}@example.com"
TEST_USER_PASSWORD = "password123"
TEST_USERNAME = f"testuser{TIMESTAMP}"

user_token = None
post_id = None


def test_post_with_author_fullname():
    """Test that posts include author full_name"""
    global user_token, post_id

    # Register user
    print("1. Registering user...")
    register_data = {
        "username": TEST_USERNAME,
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD,
        "full_name": "John Doe"  # Set full name
    }

    response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
    print(f"   Status: {response.status_code}")
    if response.status_code != 201:
        print(f"   Error: {response.json()}")
        return False

    # Login
    print("2. Logging in...")
    login_data = {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"   Status: {response.status_code}")
    if response.status_code != 200:
        print(f"   Error: {response.json()}")
        return False

    user_token = response.json().get("access_token")

    # Create post
    print("3. Creating post...")
    post_data = {
        "title": "Test Post with Author Full Name",
        "content": "This post should include author full name in the response"
    }

    headers = {"Authorization": f"Bearer {user_token}"}
    response = requests.post(
        f"{BASE_URL}/posts", json=post_data, headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code != 201:
        print(f"   Error: {response.json()}")
        return False

    post_id = response.json().get("id")
    print(f"   Post ID: {post_id}")

    # Get post and check for author full_name
    print("4. Getting post to verify author full_name...")
    response = requests.get(f"{BASE_URL}/posts/{post_id}")
    print(f"   Status: {response.status_code}")

    if response.status_code != 200:
        print(f"   Error: {response.json()}")
        return False

    post = response.json()
    print(f"\n   Full Response:")
    print(json.dumps(post, indent=2))

    if "author" in post and post["author"]:
        author = post["author"]
        print(f"\n✓ Author found in response")
        print(f"  - ID: {author.get('id')}")
        print(f"  - Username: {author.get('username')}")
        print(f"  - Full Name: {author.get('full_name')}")

        if author.get('full_name') == "John Doe":
            print("\n✓ PASS: Author full_name is correctly returned!")
            return True
        else:
            print(
                f"\n✗ FAIL: Author full_name is not correct. Expected 'John Doe', got '{author.get('full_name')}'")
            return False
    else:
        print(f"\n✗ FAIL: Author not found in response")
        return False


if __name__ == "__main__":
    print("="*60)
    print("TEST: Post API with Author Full Name")
    print("="*60 + "\n")

    if test_post_with_author_fullname():
        print("\n" + "="*60)
        print("✓ TEST PASSED")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("✗ TEST FAILED")
        print("="*60)
