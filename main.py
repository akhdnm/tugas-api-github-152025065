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


def ambil_repo(username):
    """Mengambil daftar repository milik user dari GitHub API."""
    url = f"https://api.github.com/users/{username}/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def main():
    username = input("Masukkan username GitHub: ").strip()
    data_user = ambil_user(username)

    if data_user is None:
        print(f"User '{username}' tidak ditemukan.")
        return

    tampilkan_profil(data_user)

    repos = ambil_repo(username)
    if repos is not None:
        print("\n=== 5 Repository Pertama ===")
        if not repos:
            print("Belum ada repository publik.")
        else:
            for i, repo in enumerate(repos[:5], start=1):
                bahasa = repo.get("language") or "Tidak diketahui"
                print(f"{i}. {repo.get('name')} ({bahasa})")
    else:
        print("\nGagal mengambil daftar repository.")


if __name__ == "__main__":
    main()


