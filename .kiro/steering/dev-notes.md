---
inclusion: manual
---

# Development Notes

## Архитектура

### Entities (src/entities/)
- player.py - игрок с физикой, бустами, coyote time, jump buffering
- entity.py - монеты и враги
- powerup.py - временные бусты (speed, jump)

### Systems (src/systems/)
- physics.py - PhysicsBody для всех объектов, SpatialHash для оптимизации коллизий
- particle.py - система частиц с object pooling
- audio.py - менеджер звуков (готов к расширению)
- input_handler.py - обработка ввода (не используется пока)

### World (src/world/)
- level.py - генерация платформ, врагов, монет, powerups
- camera.py - следование за игроком

### Utils (src/utils/)
- object_pool.py - переиспользование объектов для производительности

## Оптимизации

1. **Spatial Hash** - быстрый поиск коллизий O(1) вместо O(n)
2. **Object Pool** - переиспользование частиц, избегаем GC
3. **Delta Time** - независимость от FPS
4. **Lazy Loading** - готово к добавлению ассетов

## Game Feel

- Coyote Time (0.1s) - прыжок после схода с платформы
- Jump Buffering (0.1s) - запоминание нажатия прыжка
- Variable Jump Height - отпускание кнопки = меньше прыжок
- Particle Feedback - визуальный отклик на действия
- Enemy Stomp - прыжок сверху убивает врага

## Следующие шаги

- [ ] Добавить спрайты вместо прямоугольников
- [ ] Звуковые эффекты
- [ ] Больше типов врагов
- [ ] Чекпоинты
- [ ] Меню и UI
- [ ] Сохранение прогресса
- [ ] Процедурная генерация уровней
