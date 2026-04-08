# MTProxy Telegram Bot

Бот для выдачи персональных MTProto-токенов сотрудникам.

## Структура проекта

```
mtproxy_bot/
├── bot.py              # Точка входа
├── config.py           # Настройки из .env
├── requirements.txt
├── .env.example        # Пример конфига
├── data/
│   └── database.json   # БД (создаётся автоматически)
├── handlers/
│   ├── user.py         # Логика для рядовых пользователей
│   └── admin.py        # Панель администратора
└── utils/
    ├── db.py           # Работа с базой данных
    └── keyboards.py    # Кнопки
```

## Установка

```bash
# 1. Клонировать / распаковать проект
cd mtproxy_bot

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Создать .env из примера
cp .env.example .env
# Заполнить BOT_TOKEN и ADMIN_IDS

# 4. Запустить
python bot.py
```

## Первый запуск

1. Запустить бота
2. Написать боту `/admin` — откроется панель администратора
3. Нажать **➕ Добавить токен** и вставить MTProto-ссылки
4. Раздать ссылку на бота сотрудникам

## Команды

**Для всех:**
- `/start` — главное меню

**Для администраторов:**
- `/admin` — панель управления
- `/cancel` — отмена текущего действия

## Как работает

- Каждый сотрудник получает **свой личный токен** из пула
- Если токен перестал работать — нажимает «Обновить токен», бот выдаёт новый автоматически
- Администратор видит статистику и может добавлять/удалять токены
- База данных хранится в `data/database.json`

## Запуск на сервере (systemd)

```ini
[Unit]
Description=MTProxy Bot
After=network.target

[Service]
WorkingDirectory=/opt/mtproxy_bot
ExecStart=/usr/bin/python3 bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable mtproxy-bot
sudo systemctl start mtproxy-bot
sudo systemctl status mtproxy-bot
```
