package com.metroidvania.characters;

import static org.junit.jupiter.api.Assertions.*;

import com.badlogic.gdx.math.Vector2;
import org.junit.jupiter.api.Test;

class EnemyHealthIntegrationTest {

    @Test
    void enemy_implimente_damageable() {
        Enemy enemy = new BasicEnemy(new Vector2(100f, 60f), 32f, 32f, 50);
        assertInstanceOf(Damageable.class, enemy);
    }

    @Test
    void enemy_takeDamage_delegue_a_health() {
        Enemy enemy = new BasicEnemy(new Vector2(100f, 60f), 32f, 32f, 50);
        assertEquals(50, enemy.getHealth().getCurrentHealth());
        enemy.takeDamage(20);
        assertEquals(30, enemy.getHealth().getCurrentHealth());
        assertFalse(enemy.isDead());
    }

    @Test
    void enemy_isDead_delegue_a_health() {
        Enemy enemy = new BasicEnemy(new Vector2(100f, 60f), 32f, 32f, 10);
        enemy.takeDamage(10);
        assertTrue(enemy.isDead());
        assertEquals(0, enemy.getHealth().getCurrentHealth());
    }

    @Test
    void enemy_constructeur_existant_preserve() {
        Enemy enemy = new BasicEnemy(new Vector2(100f, 60f), 32f, 32f, 42);
        assertNotNull(enemy.getHealth());
        assertEquals(42, enemy.getHealth().getMaxHealth());
    }
}
