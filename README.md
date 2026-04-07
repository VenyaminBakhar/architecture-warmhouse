# Project_template


# Задание 1. Анализ и планирование

### 1. Описание функциональности монолитного приложения

**Управление отоплением:**

Пользователи могут удалённо управлять температурой отопления в своих домах.

**Мониторинг температуры:**

Система получает данные о температуре с датчиков, установленных в домах.
Пользователи могут просматривать текущую температуру в своих домах через веб-интерфейс.

### 2. Анализ архитектуры монолитного приложения

- Язык программирования: Go
- База данных: PostgreSQL
- Архитектура: Монолитная, все компоненты системы (обработка запросов, бизнес-логика, работа с данными) находятся в рамках одного приложения.
- Взаимодействие: Синхронное, запросы обрабатываются последовательно.
- Масштабируемость: Ограничена, так как монолит сложно масштабировать по частям.
- Развертывание: Требует остановки всего приложения.

### 3. Определение доменов и границы контекстов

####  Домен "Управление устройствами"
Управление жизненным циклом устройств и его целевыми параметрами

####  Домен "Мониторинг устройств"
Сбор показаний устройств

### **4. Проблемы монолитного решения**

- Нет возможности масштабировать независимую функциональность раздельно
- Нет возможности проводить развертывание независимой функциональности раздельно
- Потенциальные конфликты при разработке с ростом кодовой базы и команды

### 5. Визуализация контекста системы — диаграмма С4

```markdown
![as-is-C4-context.svg](docs/diagrams/c4/as-is/context/as-is-C4-context.svg)
```

# Задание 2. Проектирование микросервисной архитектуры

**Диаграмма контейнеров (Containers)**
```markdown
![to-be-C4-container.svg](docs/diagrams/c4/to-be/container/to-be-C4-container.svg)
```

**Диаграмма компонентов (Components)**

```markdown
![to-be-C4-component-auth-service.svg](docs/diagrams/c4/to-be/component/to-be-C4-component-auth-service.svg)
```

```markdown
![to-be-C4-component-automation-service.svg](docs/diagrams/c4/to-be/component/to-be-C4-component-automation-service.svg)
```

```markdown
![to-be-C4-component-device-control-service.svg](docs/diagrams/c4/to-be/component/to-be-C4-component-device-control-service.svg)
```

```markdown
![to-be-C4-component-home-service.svg](docs/diagrams/c4/to-be/component/to-be-C4-component-home-service.svg)
```

```markdown
![to-be-C4-component-telemetry-service.svg](docs/diagrams/c4/to-be/component/to-be-C4-component-telemetry-service.svg)
```

# Задание 3. Разработка ER-диаграммы

```markdown
![er.svg](docs/diagrams/er/er.svg)
```

# Задание 4. Создание и документирование API

### 1. Тип API

1. Запросы пользователя

Для взаимодействия клиента с сервисом используется REST API по следующим причинам:
- Клиент управляет состоянием ресурсов(дом, устройство, сценарии) что соответствует REST подходу
- REST прост в реализации и широко распространен(упрощается поиск специалистов и информации о нем)
- REST использует "stateless" подход, что упрощает масштабирование

2. Автоматизация сценариев

Для выполнения сценариев используется event-driven подход с использванием асинхронных очередей по следующим причинам:
- Выполнение сценариев является реакцией на события, что соответствует event-driven подходу
- Низкая связанность сервисов
- Kafka предоставляет простой способ масштабирования из коробки
- Возможность самостоятельно управлять нагрузкой в сервисах-потребителях(backpressure)

### 2. Документация API

```markdown
[openapi.yaml](docs/api/openapi.yaml)
```

# Задание 5. Работа с docker и docker-compose

Перейдите в apps.

Там находится приложение-монолит для работы с датчиками температуры. В README.md описано как запустить решение.

Вам нужно:

1) сделать простое приложение temperature-api на любом удобном для вас языке программирования, которое при запросе /temperature?location= будет отдавать рандомное значение температуры.

Locations - название комнаты, sensorId - идентификатор названия комнаты

```
	// If no location is provided, use a default based on sensor ID
	if location == "" {
		switch sensorID {
		case "1":
			location = "Living Room"
		case "2":
			location = "Bedroom"
		case "3":
			location = "Kitchen"
		default:
			location = "Unknown"
		}
	}

	// If no sensor ID is provided, generate one based on location
	if sensorID == "" {
		switch location {
		case "Living Room":
			sensorID = "1"
		case "Bedroom":
			sensorID = "2"
		case "Kitchen":
			sensorID = "3"
		default:
			sensorID = "0"
		}
	}
```

2) Приложение следует упаковать в Docker и добавить в docker-compose. Порт по умолчанию должен быть 8081

3) Кроме того для smart_home приложения требуется база данных - добавьте в docker-compose файл настройки для запуска postgres с указанием скрипта инициализации ./smart_home/init.sql

Для проверки можно использовать Postman коллекцию smarthome-api.postman_collection.json и вызвать:

- Create Sensor
- Get All Sensors

Должно при каждом вызове отображаться разное значение температуры

Ревьюер будет проверять точно так же.