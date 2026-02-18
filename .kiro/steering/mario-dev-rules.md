---
inclusion: always
---

# Mario Project Development Rules

## Code Quality
- Минимальный код, максимальная функциональность
- Один класс = одна ответственность
- Никаких магических чисел - только константы
- DRY принцип строго

## Architecture
- Разделение: entities, systems, components
- Слабая связанность между модулями
- Легко расширяемая структура

## Performance
- 60 FPS обязательно
- Оптимизация коллизий (spatial partitioning если нужно)
- Ленивая загрузка ресурсов
- Переиспользование объектов

## Game Design
- Плавное управление
- Точная физика
- Responsive controls
- Визуальный feedback

## No Documentation
- Только код и комментарии в коде где критично
- Никаких README, CHANGELOG без запроса
