"""
OAuth 2.0 Authorization Code Flow Implementation
Лабораторная работа по практическому применению OAuth 2.0 в Python
"""

from requests_oauthlib import OAuth2Session
import os

# Конфигурация OAuth приложения
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8000/callback"
AUTHORIZATION_BASE_URL = "https://github.com/login/oauth/authorize"
TOKEN_URL = "https://github.com/login/oauth/access_token"
SCOPE = ["read:user"]  # выберите необходимые scopes

def main():
    """
    Основная функция для выполнения OAuth 2.0 Authorization Code Flow
    """
    # Проверка наличия необходимых переменных окружения
    if not CLIENT_ID or not CLIENT_SECRET:
        print("Ошибка: Необходимо установить переменные окружения CLIENT_ID и CLIENT_SECRET")
        print("Пример: export CLIENT_ID='your_client_id'")
        print("        export CLIENT_SECRET='your_client_secret'")
        return
    
    # Создание OAuth сессии
    oauth = OAuth2Session(CLIENT_ID, redirect_uri=REDIRECT_URI, scope=SCOPE)
    
    # Формирование URL авторизации
    authorization_url, state = oauth.authorization_url(AUTHORIZATION_BASE_URL)
    
    print("=" * 60)
    print("OAuth 2.0 Authorization Code Flow")
    print("=" * 60)
    print(f"\nПерейдите по ссылке для авторизации:\n{authorization_url}\n")
    print(f"State (для защиты от CSRF): {state}\n")
    print("После авторизации GitHub перенаправит вас на redirect_uri")
    print("Скопируйте полный URL из адресной строки браузера\n")
    
    # Получение redirect URL от пользователя
    redirect_response = input("Вставьте полный URL перенаправления: ").strip()
    
    try:
        # Обмен авторизационного кода на access token
        print("\nОбмениваю авторизационный код на access token...")
        token = oauth.fetch_token(
            TOKEN_URL,
            authorization_response=redirect_response,
            client_secret=CLIENT_SECRET
        )
        
        print("\n" + "=" * 60)
        print("Токен успешно получен!")
        print("=" * 60)
        print(f"\nAccess Token: {token.get('access_token', 'N/A')[:20]}...")
        print(f"Token Type: {token.get('token_type', 'N/A')}")
        print(f"Scope: {token.get('scope', 'N/A')}\n")
        
        # Использование токена для запроса защищённого ресурса
        print("Запрашиваю информацию о пользователе...")
        r = oauth.get("https://api.github.com/user")
        
        if r.status_code == 200:
            user_data = r.json()
            print("\n" + "=" * 60)
            print("Данные пользователя GitHub:")
            print("=" * 60)
            print(f"Логин: {user_data.get('login', 'N/A')}")
            print(f"Имя: {user_data.get('name', 'N/A')}")
            print(f"Email: {user_data.get('email', 'N/A')}")
            print(f"Биография: {user_data.get('bio', 'N/A')}")
            print(f"Публичных репозиториев: {user_data.get('public_repos', 0)}")
            print(f"Подписчиков: {user_data.get('followers', 0)}")
            print(f"Подписок: {user_data.get('following', 0)}")
        else:
            print(f"\nОшибка при запросе данных: {r.status_code}")
            print(r.text)
            
    except Exception as e:
        print(f"\nОшибка при выполнении OAuth flow: {e}")
        print("Проверьте правильность введённого URL и настройки приложения")

if __name__ == "__main__":
    main()

