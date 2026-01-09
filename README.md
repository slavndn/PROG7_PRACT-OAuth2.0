# Лабораторная работа: Практика OAuth 2.0 в Python

Реализация OAuth 2.0 Authorization Code Flow с использованием библиотеки `requests-oauthlib` для работы с GitHub API.

## Описание

Проект демонстрирует практическое применение протокола OAuth 2.0 для получения доступа к защищённым ресурсам без передачи логина и пароля. Реализован поток Authorization Code Flow для работы с GitHub API.

## Требования

- Python 3.11+
- Зарегистрированное OAuth приложение на GitHub

## Установка

1. Клонируйте репозиторий или скачайте файлы проекта

2. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate  # для macOS/Linux
# или
venv\Scripts\activate  # для Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Настройка

1. Зарегистрируйте новое OAuth приложение на GitHub:
   - Перейдите в Settings → Developer settings → OAuth Apps
   - Нажмите "New OAuth App"
   - Укажите:
     - **Application name**: любое название
     - **Homepage URL**: `http://localhost:8000`
     - **Authorization callback URL**: `http://localhost:8000/callback`
   - Сохраните `Client ID` и `Client Secret`

2. Установите переменные окружения:
```bash
export CLIENT_ID="your_client_id"
export CLIENT_SECRET="your_client_secret"
```

Или создайте файл `.env` (не коммитьте его в репозиторий!) и используйте библиотеку `python-dotenv`.

## Использование

Запустите скрипт:
```bash
python oauth_client.py
```

Следуйте инструкциям:
1. Скопируйте URL авторизации из консоли
2. Откройте его в браузере и авторизуйтесь в GitHub
3. После подтверждения доступа GitHub перенаправит вас на `http://localhost:8000/callback`
4. Скопируйте полный URL из адресной строки браузера
5. Вставьте URL в консоль
6. Скрипт получит access token и выведет информацию о вашем профиле GitHub

## Структура проекта

```
lrOAuth2.0/
├── oauth_client.py      # Основной скрипт с реализацией OAuth 2.0
├── requirements.txt     # Зависимости проекта
├── .gitignore          # Игнорируемые файлы для Git
└── README.md           # Документация проекта
```

## Теоретические основы

### Роли в OAuth 2.0:
- **Resource Owner** (владелец ресурса) - пользователь
- **Client** (приложение) - наше приложение
- **Authorization Server** (сервер авторизации) - GitHub
- **Resource Server** (сервер ресурсов) - GitHub API

### Authorization Code Flow:
1. Клиент перенаправляет пользователя на сервер авторизации
2. Пользователь авторизуется и подтверждает доступ
3. Сервер возвращает authorization code через redirect_uri
4. Клиент обменивает code на access token (используя client_secret)
5. Клиент использует access token для доступа к ресурсам

