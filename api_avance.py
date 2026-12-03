import time
import requests


def get_avec_retries(url, params=None, essais=3, pause=2):
    for essai in range(1, essais + 1):
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code in (429, 500, 502, 503, 504):
                print(f"Essai {essai}/{essais} : code {response.status_code}, on attend {pause * essai} s")
                time.sleep(pause * essai)
                continue
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            print(f"Essai {essai}/{essais} : réseau lent ou coupé, on attend {pause * essai} s")
            time.sleep(pause * essai)
        except requests.exceptions.HTTPError as e:
            print("Erreur définitive :", e)
            return None
    print("Abandon après", essais, "essais")
    return None


def recuperer_tout(url, taille_page=5, max_pages=3):
    resultats = []
    for page in range(1, max_pages + 1):
        donnees = get_avec_retries(url, params={"_page": page, "_limit": taille_page})
        if not donnees:
            break
        resultats.extend(donnees)
    return resultats


if __name__ == "__main__":
    posts = recuperer_tout("https://jsonplaceholder.typicode.com/posts")
    print(len(posts), "posts récupérés")
    print(posts[0]["title"])