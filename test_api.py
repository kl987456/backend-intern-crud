import requests

BASE_URL = "http://127.0.0.1:8000"

def test_blog_api():
    # Step 1: Register a new user
    username = "test_user"
    password = "test_password"
    print("🔹 Registering user...")
    r = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": username,
        "password": password
    })
    if r.status_code == 400:
        print("ℹ️ User already exists, continuing...")
    elif r.status_code != 201:
        raise Exception(f"Register failed: {r.text}")
    else:
        print("✅ User registered")

    # Step 2: Login
    print("🔹 Logging in...")
    r = requests.post(f"{BASE_URL}/api/auth/login", data={
        "username": username,
        "password": password
    })
    if r.status_code != 200:
        raise Exception(f"Login failed: {r.text}")
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("✅ Logged in")

    # Step 3: Create a post
    print("🔹 Creating post...")
    r = requests.post(f"{BASE_URL}/api/posts", json={
        "title": "My Test Post",
        "content": "This is a post created during automated testing."
    }, headers=headers)
    if r.status_code != 201:
        raise Exception(f"Create post failed: {r.text}")
    post_id = r.json()["id"]
    print(f"✅ Post created (id={post_id})")

    # Step 4: Get all posts
    print("🔹 Fetching posts...")
    r = requests.get(f"{BASE_URL}/api/posts")
    if r.status_code != 200:
        raise Exception(f"Fetch posts failed: {r.text}")
    print(f"✅ Found {len(r.json())} posts")

    # Step 5: Like the post
    print("🔹 Liking the post...")
    r = requests.post(f"{BASE_URL}/api/posts/{post_id}/like", headers=headers)
    if r.status_code not in (201, 409):  # 409 = already liked
        raise Exception(f"Like failed: {r.text}")
    print("✅ Post liked (or already liked)")

    # Step 6: Add a comment
    print("🔹 Adding comment...")
    r = requests.post(f"{BASE_URL}/api/posts/{post_id}/comment", json={
        "content": "Nice post!"
    }, headers=headers)
    if r.status_code != 201:
        raise Exception(f"Add comment failed: {r.text}")
    print("✅ Comment added")

    # Step 7: Check /me endpoint
    print("🔹 Fetching current user...")
    r = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
    if r.status_code != 200:
        raise Exception(f"/me failed: {r.text}")
    print(f"✅ Current user: {r.json()['username']}")

    print("\n🎉 All tests passed successfully!")

if __name__ == "__main__":
    test_blog_api()
