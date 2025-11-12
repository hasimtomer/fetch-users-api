import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    
    try:
        # API call
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors
        
        users = response.json()
        if not users:
            print("No users found in API response.")
            return

        for index, user in enumerate(users, start=1):
            name = user.get("name", "N/A")
            username = user.get("username", "N/A")
            email = user.get("email", "N/A")
            city = user.get("address", {}).get("city", "N/A")

            # Bonus: Only show users whose city starts with 'S'
            if not city.lower().startswith('s'):
                continue

            print(f"User {index}:")
            print(f"Name: {name}")
            print(f"Username: {username}")
            print(f"Email: {email}")
            print(f"City: {city}")
            print("-" * 40)

    except requests.exceptions.RequestException as e:
        print(f"Error fetching users: {e}")

if __name__ == "__main__":
    fetch_users()
