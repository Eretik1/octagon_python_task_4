Шаг 1. Создайте и активируйте виртуальное окружение:

    python3 -m venv venv
    source venv/bin/activate


Шаг 2. Установите зависимости:

    pip install -r requirements.txt


Шаг 3. Настройте переменные окружения:

    Создайте в корне проекта файл .env со следующим содержанием (подставьте свои данные):

    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=octagon_db
    DB_USER=octagon
    DB_PASSWORD=ваш_пароль


Шаг 4. Создайте таблицы и заполните тестовыми данными:

    python -m app.init_db


Шаг 5. Запустите сервер:

    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
    

Шаг 6. Откройте swagger-документацию:

    http://localhost:8000/docs