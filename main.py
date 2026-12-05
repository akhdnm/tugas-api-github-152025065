import requests


def ambil_user(username):
    """Mengambil data profil user dari GitHub API."""
    url = f"https://api.github.com/users/{username}"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def tampilkan_profil(data):
    """Menampilkan informasi profil user GitHub di terminal."""
    print("\n=== Profil GitHub ===")
    print(f"Username    : {data.get('login')}")
    print(f"Nama        : {data.get('name')}")
    print(f"Repo Publik : {data.get('public_repos')}")
    print(f"Followers   : {data.get('followers')}")
    print(f"Following   : {data.get('following')}")
    print(f"Dibuat pada : {data.get('created_at')}")

