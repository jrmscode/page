from page.entity import Entity


def test_entity_position():
    entity = Entity(100, 50)

    assert entity.x == 100
    assert entity.y == 50


def test_entity_dimensions():
    entity = Entity(100, 50)

    assert entity.width == 28
    assert entity.height == 28


def test_entity_collision():
    player = Entity(100, 100)
    enemy = Entity(120, 100)

    assert player.rect.colliderect(enemy.rect)


def test_entity_no_collision():
    player = Entity(100, 100)
    enemy = Entity(200, 200)

    assert not player.rect.colliderect(enemy.rect)
