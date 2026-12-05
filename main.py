import requests


def ambil_user(username):
    """Mengambil data profil user dari GitHub API."""
    url = f"https://api.github.com/users/{username}"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None
