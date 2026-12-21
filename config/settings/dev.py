from .base import *  # noqa: F401,F403

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# Панель отладки подключается только в разработке: в prod её быть не должно.
INSTALLED_APPS += ["debug_toolbar"]  # noqa: F405
MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")  # noqa: F405
INTERNAL_IPS = env.list("INTERNAL_IPS", default=["127.0.0.1"])  # noqa: F405

# В контейнере запрос приходит от адреса docker-сети, а не с 127.0.0.1,
# поэтому панель показываем по признаку DEBUG: в prod её всё равно нет.
DEBUG_TOOLBAR_CONFIG = {"SHOW_TOOLBAR_CALLBACK": lambda request: DEBUG}

# SQL-запросы в консоль. Включается точечно: для повседневной работы вывод слишком шумный,
# поэтому блок оставлен закомментированным — постоянное наблюдение удобнее в debug toolbar.
# LOGGING["loggers"]["django.db.backends"] = {  # noqa: F405
#     "handlers": ["console"],
#     "level": "DEBUG",
#     "propagate": False,
# }
